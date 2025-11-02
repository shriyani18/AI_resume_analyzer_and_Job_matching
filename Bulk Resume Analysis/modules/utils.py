import zipfile
import os
import docx2txt
from PyPDF2 import PdfReader

def unzip_resumes(zip_file, extract_to="temp_resumes"):
    if not os.path.exists(extract_to):
        os.makedirs(extract_to)

    with zipfile.ZipFile(zip_file, "r") as zip_ref:
        zip_ref.extractall(extract_to)

    return extract_to


def extract_text(file_path):
    """
    Extract readable text from PDF or DOCX files.
    """
    text = ""

    if file_path.lower().endswith(".pdf"):
        try:
            with open(file_path, "rb") as f:
                reader = PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() or ""
        except Exception:
            text = ""

    elif file_path.lower().endswith(".docx"):
        try:
            text = docx2txt.process(file_path)
        except Exception:
            text = ""

    else:
        text = ""

    return text.strip()
