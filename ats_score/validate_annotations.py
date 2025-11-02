#!/usr/bin/env python3
"""
validate_annotations.py

Usage:
  python validate_annotations.py annotations.jsonl
  python validate_annotations.py annotations.jsonl --out fixed.jsonl --report report.csv --fix

Checks JSONL exports from Doccano for:
 - out-of-bounds offsets
 - empty/whitespace-only spans
 - overlapping spans
 - attempts to locate the annotated substring with whitespace-insensitive search
Outputs a summary and can optionally write a corrected JSONL and CSV report.

Works with lines that contain:
  {"id": ..., "text": "...", "label": [[start,end,"TAG"], ...], ...}
or "labels" key.
"""

import json
import re
import argparse
import csv
import sys
from pathlib import Path

ZERO_WIDTH = ["\u200b", "\u200c", "\u200d", "\ufeff"]

def clean_for_search(s: str) -> str:
    # normalize CRLF -> LF, replace NBSP & zero-width with spaces or remove them
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = s.replace("\xa0", " ")
    for z in ZERO_WIDTH:
        s = s.replace(z, "")
    return s

def make_ws_insensitive_pattern(s: str) -> str:
    """Build a regex pattern that matches the tokens in s with flexible whitespace between them."""
    tokens = re.split(r'\s+', s.strip())
    tokens = [t for t in tokens if t != ""]
    if not tokens:
        return None
    escaped = [re.escape(t) for t in tokens]
    # allow any whitespace (including newline) between tokens
    pattern = r'\s*'.join(escaped)
    return pattern

def fuzzy_find(sub: str, text_for_search: str):
    """
    Try to locate 'sub' inside 'text_for_search'.
    1) Exact find
    2) Whitespace-insensitive regex find (tokens joined with \s*)
    Returns (start, end) or None
    """
    if not sub:
        return None
    # exact
    idx = text_for_search.find(sub)
    if idx != -1:
        return idx, idx + len(sub)
    # whitespace-insensitive pattern
    pat = make_ws_insensitive_pattern(sub)
    if not pat:
        return None
    m = re.search(pat, text_for_search, flags=re.UNICODE)
    if m:
        return m.start(), m.end()
    return None

def load_labels(obj):
    # support "label", "labels" keys; also handle if labels are dict type
    if "label" in obj and obj["label"] is not None:
        labels = obj["label"]
    elif "labels" in obj and obj["labels"] is not None:
        labels = obj["labels"]
    else:
        labels = []
    # If labels came as dict: { "TAG": [[start,end], ...], ... } (less common), flatten
    if isinstance(labels, dict):
        flat = []
        for tag, spans in labels.items():
            for sp in spans:
                if len(sp) >= 2:
                    start = int(sp[0]); end = int(sp[1])
                    flat.append([start, end, tag])
        return flat
    return labels

def validate_file(path, fix=False, out_path=None, report_csv=None, encoding="utf-8"):
    path = Path(path)
    assert path.exists(), f"File not found: {path}"

    results = []   # collect issue dicts for CSV/report
    fixed_lines = []  # if fix == True, we store corrected objects here
    total = 0
    total_issues = 0

    with path.open("r", encoding=encoding) as f:
        for lineno, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except Exception as e:
                print(f"[LINE {lineno}] JSON parse error: {e}")
                total_issues += 1
                continue

            total += 1
            text = obj.get("text") or obj.get("content") or ""
            orig_text = text
            text_for_search = clean_for_search(orig_text)
            labels = load_labels(obj)
            issues = []
            # check label container type
            if not isinstance(labels, list):
                issues.append(("INVALID_LABEL_FORMAT", None, None, "labels not a list"))
                total_issues += 1

            # Validate each label
            corrected_labels = []
            for li, lab in enumerate(labels):
                # handle different label shapes
                try:
                    start, end = int(lab[0]), int(lab[1])
                    tag = lab[2] if len(lab) > 2 else None
                except Exception as e:
                    issues.append(("INVALID_LABEL_ENTRY", li, None, f"cannot parse label entry: {lab}"))
                    total_issues += 1
                    continue

                # basic bounds checks
                if start < 0 or end < 0 or start >= end or end > len(orig_text):
                    issues.append(("OUT_OF_BOUNDS", li, (start, end), f"text length {len(orig_text)}"))
                    total_issues += 1
                    # try fuzzy find trimmed substring as possible correction if span partially in range
                    # but if out-of-bounds we may attempt correction below
                span_text = ""
                if 0 <= start < len(orig_text) and 0 < end <= len(orig_text) and start < end:
                    span_text = orig_text[start:end]
                else:
                    span_text = ""
                span_text_for_report = span_text

                # whitespace-only or empty
                if span_text.strip() == "":
                    # attempt trim suggestion if span exists
                    left_trim = 0
                    right_trim = 0
                    if span_text:
                        left_trim = len(span_text) - len(span_text.lstrip())
                        right_trim = len(span_text) - len(span_text.rstrip())
                        new_start = start + left_trim
                        new_end = end - right_trim
                        if new_start < new_end and 0 <= new_start < len(orig_text) and 0 < new_end <= len(orig_text):
                            issues.append(("WHITESPACE_SPAN", li, (start, end), f"trim suggestion -> ({new_start},{new_end})"))
                            total_issues += 1
                    else:
                        issues.append(("EMPTY_SPAN", li, (start, end), "extracted span empty or out-of-bounds"))
                        total_issues += 1

                # Fuzzy locate trimmed span in text_for_search to see if offsets shifted
                trimmed = span_text.strip()
                suggestion = None
                if trimmed:
                    # use cleaned search text to find trimmed
                    found = fuzzy_find(trimmed, text_for_search)
                    if found:
                        # map found indices back to original text positions:
                        # Since we only cleaned zero-width and normalized CRLF->LF and NBSP replaced with space,
                        # returned indices correspond to text_for_search; but those changes don't change relative positions drastically.
                        # We'll compute mapping by searching for the found substring in original text (literal) first.
                        found_start, found_end = found
                        # Try mapping found substring back into original_text by locating the exact substring (may work)
                        found_sub = text_for_search[found_start:found_end]
                        # attempt to locate found_sub in original text; if not found, try its trimmed version
                        pos_in_orig = orig_text.find(found_sub)
                        if pos_in_orig == -1:
                            pos_in_orig = orig_text.find(found_sub.replace("\n", " "))
                        if pos_in_orig != -1:
                            suggestion = (pos_in_orig, pos_in_orig + len(found_sub))
                        else:
                            # fallback: use found indices relative to text_for_search, but we can't reliably convert to orig
                            suggestion = (found_start, found_end)

                    # if found but different from original span, propose correction
                    if suggestion:
                        # choose whether suggestion differs from original
                        if not (0 <= start < len(orig_text) and 0 < end <= len(orig_text) and start < end and suggestion[0] == start and suggestion[1] == end):
                            issues.append(("FUZZY_MATCH_SUGGEST", li, (start, end), f"suggest -> {suggestion}"))
                            total_issues += 1

                corrected_labels.append([start, end, tag])

            # Check overlaps
            spans_sorted = sorted([(int(l[0]), int(l[1]), (i, l[2])) for i,l in enumerate(labels) if isinstance(l, (list,tuple)) and len(l)>=2], key=lambda x: x[0])
            for i in range(1, len(spans_sorted)):
                prev_s, prev_e, prev_meta = spans_sorted[i-1]
                cur_s, cur_e, cur_meta = spans_sorted[i]
                if cur_s < prev_e:  # overlap
                    issues.append(("OVERLAP", None, (prev_s, prev_e, cur_s, cur_e), f"labels {prev_meta} and {cur_meta} overlap"))
                    total_issues += 1

            # store result
            results.append({
                "line": lineno,
                "id": obj.get("id"),
                "issues": issues,
                "n_labels": len(labels)
            })

            # Apply fixes if requested: naive strategy:
            if fix:
                new_labels = []
                for li, lab in enumerate(labels):
                    try:
                        start, end = int(lab[0]), int(lab[1])
                        tag = lab[2] if len(lab) > 2 else None
                    except:
                        continue
                    span_text = orig_text[start:end] if 0 <= start < len(orig_text) and 0 < end <= len(orig_text) and start < end else ""
                    # trimmed suggestion
                    if span_text.strip() == "" and span_text:
                        # trim whitespace edges
                        left_trim = len(span_text) - len(span_text.lstrip())
                        right_trim = len(span_text) - len(span_text.rstrip())
                        new_start = start + left_trim
                        new_end = end - right_trim
                        if new_start < new_end:
                            start, end = new_start, new_end
                    # fuzzy suggestion
                    trimmed = span_text.strip()
                    if trimmed:
                        found = fuzzy_find(trimmed, text_for_search)
                        if found:
                            found_start, found_end = found
                            found_sub = text_for_search[found_start:found_end]
                            pos_in_orig = orig_text.find(found_sub)
                            if pos_in_orig != -1:
                                start, end = pos_in_orig, pos_in_orig + len(found_sub)
                    new_labels.append([start, end, tag])
                obj_out = obj.copy()
                # replace label key
                if "label" in obj:
                    obj_out["label"] = new_labels
                elif "labels" in obj:
                    obj_out["labels"] = new_labels
                else:
                    obj_out["label"] = new_labels
                fixed_lines.append(obj_out)
            else:
                fixed_lines.append(obj)

    # Summary report
    print("="*60)
    print(f"File: {path}, records checked: {total}, total issues found (approx): {total_issues}")
    print("="*60)
    # print detailed list
    problem_lines = [r for r in results if r["issues"]]
    for r in problem_lines:
        print(f"[LINE {r['line']}] id={r['id']} labels={r['n_labels']} issues={len(r['issues'])}")
        for it in r['issues']:
            code, li, span, msg = it
            print(f"  - {code} | label_index={li} | span={span} | {msg}")
    if not problem_lines:
        print("No issues found. All spans look consistent (basic checks).")

    # write out fixed JSONL if requested
    if fix and out_path:
        outp = Path(out_path)
        with outp.open("w", encoding=encoding) as wf:
            for obj in fixed_lines:
                wf.write(json.dumps(obj, ensure_ascii=False) + "\n")
        print(f"Wrote fixed JSONL to {outp}")

    # write CSV report if requested
    if report_csv:
        csvp = Path(report_csv)
        with csvp.open("w", newline='', encoding=encoding) as cf:
            writer = csv.writer(cf)
            writer.writerow(["line","id","n_labels","issue_count","issues"])
            for r in results:
                writer.writerow([r["line"], r["id"], r["n_labels"], len(r["issues"]), json.dumps(r["issues"], ensure_ascii=False)])
        print(f"Wrote CSV report to {csvp}")

    return total, total_issues

def main():
    parser = argparse.ArgumentParser(description="Validate Doccano JSONL offsets and optionally attempt fixes.")
    parser.add_argument("jsonl", help="path to JSONL file (Doccano export)")
    parser.add_argument("--fix", action="store_true", help="attempt automatic fixes and write out corrected JSONL")
    parser.add_argument("--out", help="output JSONL path (when --fix is used). Example: fixed.jsonl")
    parser.add_argument("--report", help="CSV report path")
    parser.add_argument("--encoding", default="utf-8", help="file encoding (default utf-8)")
    args = parser.parse_args()

    if args.fix and not args.out:
        print("ERROR: --fix requires --out <fixed.jsonl> to be specified.")
        sys.exit(1)

    validate_file(args.jsonl, fix=args.fix, out_path=args.out, report_csv=args.report, encoding=args.encoding)

if __name__ == "__main__":
    main()
