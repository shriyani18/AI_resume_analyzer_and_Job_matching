# doccano_to_hf.py
import json
from datasets import Dataset, DatasetDict
from sklearn.model_selection import train_test_split

def load_doccano(jsonl_path):
    items = []
    with open(jsonl_path, "r", encoding="utf-8") as f:
        for line in f:
            obj = json.loads(line)
            text = obj.get("text", "")
            labels = obj.get("labels", [])  # list of [start, end, label]
            items.append({"text": text, "labels": labels})
    return items

def convert_to_spanformat(items):
    # Convert each item's labels into a list of dicts for easier later processing
    data = []
    for it in items:
        spans = []
        for (start, end, label) in it["labels"]:
            spans.append({"start": start, "end": end, "label": label})
        data.append({"text": it["text"], "spans": spans})
    return data

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "labeled_resumes.jsonl"
    items = load_doccano(src)
    data = convert_to_spanformat(items)

    # Split train/val (80/20)
    train, val = train_test_split(data, test_size=0.2, random_state=42)
    ds = DatasetDict({
        "train": Dataset.from_list(train),
        "validation": Dataset.from_list(val)
    })
    ds.save_to_disk("hf_resume_dataset")
    print("Saved dataset to hf_resume_dataset/")
