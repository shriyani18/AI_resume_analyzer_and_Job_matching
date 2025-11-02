# prepare_for_doccano.py
from preclean_text import normalize_text

# Read raw resume text (extracted manually via pdfplumber/docx/pytesseract)
with open("resume_raw.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

# Clean and normalize
cleaned_text = normalize_text(raw_text)

# Save cleaned text for Doccano
with open("resume_clean.txt", "w", encoding="utf-8") as f:
    f.write(cleaned_text)

print("✅ Cleaned resume saved as resume_clean.txt → ready for Doccano upload")
