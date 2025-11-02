# resume_extractor.py
import pdfplumber
import docx
import re
from pathlib import Path

# OCR setup
_OCR_READY = True
try:
    from PIL import Image
    import pytesseract
    # Optional: If needed on Windows
    # pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
except Exception:
    _OCR_READY = False


# ---------------------------
# Extractors
# ---------------------------
def extract_text_from_pdf(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_text_from_docx(docx_file):
    d = docx.Document(docx_file)
    return "\n".join([p.text for p in d.paragraphs])


def extract_text_from_image(image_file):
    if not _OCR_READY:
        return ""
    img = Image.open(image_file)
    return pytesseract.image_to_string(img)


def extract_text_from_txt(txt_file):
    return Path(txt_file).read_text(encoding="utf-8", errors="ignore")


# ---------------------------
# Cleaning
# ---------------------------
def clean_text(text: str) -> str:
    """
    Cleans extracted resume text for readability:
    - Fix glued words
    - Normalize spaces
    - Preserve line breaks
    - Replace dashes with bullets
    """
    # Remove PDF artifacts
    text = re.sub(r'\(cid:\d+\)', '', text)

    # Fix glued words: lowercase→Uppercase, numbers→letters, etc.
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    text = re.sub(r'([A-Za-z])(\d)', r'\1 \2', text)
    text = re.sub(r'(\d)([A-Za-z])', r'\1 \2', text)

    # Known corrections
    fixes = {
        "Bachelorof": "Bachelor of",
        "Masterof": "Master of",
        "Developingan": "Developing an",
        "basedobject": "based object",
        "Java Script": "JavaScript",
        "Git Hub": "GitHub",
        "DataScience": "Data Science",
        "MachineLearning": "Machine Learning"
    }
    for bad, good in fixes.items():
        text = text.replace(bad, good)

    # Normalize spaces while keeping line breaks
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r' +\n', '\n', text)
    text = re.sub(r'\n\s*\n+', '\n\n', text)

    # Replace resume dashes with bullets
    text = re.sub(r'–\s*', '\n• ', text)   # long dash → bullet
    text = re.sub(r'—\s*', '\n• ', text)   # em dash → bullet

    # Final cleanup: strip each line
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    return "\n".join(lines).strip()


# ---------------------------
# Section segmentation
# ---------------------------
def segment_sections(text: str):
    """
    Splits resume into structured sections using headers.
    """
    sections = {
        "skills": "",
        "education": "",
        "projects": "",
        "experience": "",
        "achievements": "",
        "certifications": ""
    }

    def _extract_section(text, start, stops):
        pat = start + r"(.*?)(?=" + "|".join(stops) + "|$)"
        m = re.search(pat, text, re.S | re.I)
        return m.group(1).strip() if m else ""

    lower = text.lower()
    if "skills" in lower:
        sections["skills"] = _extract_section(text, "skills", ["education", "projects", "experience", "achievements", "certification"])
    if "education" in lower:
        sections["education"] = _extract_section(text, "education", ["skills", "projects", "experience", "achievements", "certification"])
    if "projects" in lower:
        sections["projects"] = _extract_section(text, "projects", ["skills", "education", "experience", "achievements", "certification"])
    if "experience" in lower:
        sections["experience"] = _extract_section(text, "experience", ["skills", "education", "projects", "achievements", "certification"])
    if "achievements" in lower:
        sections["achievements"] = _extract_section(text, "achievements", ["skills", "education", "projects", "experience", "certification"])
    if "certification" in lower:
        sections["certifications"] = _extract_section(text, "certification", ["skills", "education", "projects", "experience", "achievements"])

    # Clean up each section
    for key in sections:
        lines = [line.strip() for line in sections[key].split("\n") if line.strip()]
        sections[key] = "\n".join(lines)

    return sections


# ---------------------------
# Candidate Info Extraction
# ---------------------------
def extract_candidate_info(text):
    lines = text.split("\n")
    name = "Unknown"

    # --- Pre-clean text for email ---
    cleaned_text = text.replace("#", "").replace("•", "")
    # Join broken emails: "name 123@gmail.com" → "name123@gmail.com"
    cleaned_text = re.sub(r'([A-Za-z0-9._%+-])\s+(\d+@)', r'\1\2', cleaned_text)

    # --- Email extraction ---
    email_match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", cleaned_text)
    email = email_match.group(0) if email_match else "Unknown"

    # --- Phone extraction ---
    phone_match = re.search(r"(\+?\d[\d\s-]{8,15}\d)", cleaned_text)
    phone = phone_match.group(0).replace(" ", "").replace("-", "") if phone_match else "Unknown"

    # --- Name extraction (remove phone/email) ---
    if lines:
        first_line = lines[0].strip()
        cleaned_first = first_line.replace(email, "").replace(phone, "").strip()

        if 2 <= len(cleaned_first.split()) <= 5 and cleaned_first.replace(" ", "").isalpha():
            name = cleaned_first

    return {"name": name, "email": email, "phone": phone}





# ---------------------------
# Main Processing Function
# ---------------------------
def process_resume(file_path):
    # Extract raw text based on file type
    if file_path.endswith(".pdf"):
        raw_text = extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        raw_text = extract_text_from_docx(file_path)
    elif file_path.endswith((".jpg", ".jpeg", ".png")):
        raw_text = extract_text_from_image(file_path)
    elif file_path.endswith(".txt"):
        raw_text = extract_text_from_txt(file_path)
    else:
        raise ValueError("Unsupported file format")

    # Clean text
    cleaned_text = clean_text(raw_text)

    # Extract candidate info
    candidate_info = extract_candidate_info(cleaned_text)

    # Extract sections
    sections = segment_sections(cleaned_text)

    return {
        "raw_text": cleaned_text,
        "education": sections.get("education", ""),
        "projects": sections.get("projects", ""),
        "experience": sections.get("experience", ""),
        "achievements": sections.get("achievements", ""),
        "certifications": sections.get("certifications", ""),
        "skills": sections.get("skills", ""),
        "name": candidate_info.get("name", "Unknown"),
        "email": candidate_info.get("email", "Unknown"),
        "phone": candidate_info.get("phone", "Unknown"),
    }
