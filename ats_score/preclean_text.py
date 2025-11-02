# preclean_text.py
import unicodedata, re

def normalize_text(s: str) -> str:
    # 1. Normalize unicode (so é == e + ´)
    s = unicodedata.normalize("NFKC", s)
    
    # 2. Replace non-breaking spaces with normal space
    s = s.replace("\u00A0", " ")
    
    # 3. Remove PDF artifacts like (cid:123)
    s = re.sub(r'\(cid:\d+\)', '', s)
    
    # 4. Normalize line endings (Windows CRLF → LF)
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    
    # 5. Trim trailing spaces
    s = "\n".join([line.rstrip() for line in s.split("\n")])
    
    return s

if __name__ == "__main__":
    # Example usage
    with open("resume_raw.txt", "r", encoding="utf-8") as f:
        raw_text = f.read()

    cleaned = normalize_text(raw_text)

    with open("resume_clean.txt", "w", encoding="utf-8") as f:
        f.write(cleaned)
    
    print("✅ resume_clean.txt saved successfully")
