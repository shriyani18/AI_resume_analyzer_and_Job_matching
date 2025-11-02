import re
import csv
import os
from difflib import get_close_matches

# Path to skills CSV
CSV_PATH = os.path.join(os.path.dirname(__file__), "skills.csv")

def _normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    text = text.replace("-", " ").replace("/", " ")
    text = re.sub(r'[^a-z0-9+.# ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def _load_skills_csv(csv_path: str = CSV_PATH):
    skills = set()
    if not os.path.exists(csv_path):
        return []
    with open(csv_path, "r", encoding="utf-8", errors="ignore") as f:
        reader = csv.reader(f)
        for row in reader:
            for skill in row:
                skill = skill.strip()
                if skill:
                    skills.add(skill)
    return sorted(skills)

def extract_skills(text: str):
    """
    Improved skill extraction tuned for Job Descriptions:
    - Accepts near matches (Data Analysis vs Data Analyst)
    - Handles multi-word and plural forms
    - Uses fuzzy matching when direct token match fails
    """
    normalized_text = _normalize_text(text)
    tokens = set(normalized_text.split())
    skill_keywords = _load_skills_csv()
    found_skills = set()

    for skill in skill_keywords:
        skill_norm = _normalize_text(skill)
        words = skill_norm.split()

        # 1️⃣ Multi-word skill exact or partial phrase match
        if len(words) > 1:
            # exact phrase
            if skill_norm in normalized_text:
                found_skills.add(skill)
            else:
                # partial fuzzy phrase: check overlap ratio
                phrase_tokens = set(skill_norm.split())
                overlap = len(phrase_tokens & tokens) / len(phrase_tokens)
                if overlap >= 0.6:
                    found_skills.add(skill)

        # 2️⃣ Single-word skills
        else:
            if skill_norm in tokens:
                found_skills.add(skill)
            else:
                # fuzzy match for close variants (e.g., pythonic, analysts)
                matches = get_close_matches(skill_norm, list(tokens), cutoff=0.80)
                if matches:
                    found_skills.add(skill)

    return sorted(found_skills)
