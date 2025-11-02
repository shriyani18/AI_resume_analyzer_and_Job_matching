import os
from pyresparser import ResumeParser

def parse_resume(file_path: str) -> dict:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not file_path.lower().endswith(('.pdf', '.docx')):
        return {"error": "Unsupported file type"}
    
    try:
        data = ResumeParser(file_path).get_extracted_data()
    except Exception as e:
        return {"error": str(e)}
    
    if data is None:
        data = {}
    
    # Normalize fields
    fields = ["name", "email", "phone", "skills", "education", "experience"]
    parsed_data = {field: data.get(field, "") for field in fields}
    parsed_data["File Name"] = os.path.basename(file_path)
    return parsed_data
