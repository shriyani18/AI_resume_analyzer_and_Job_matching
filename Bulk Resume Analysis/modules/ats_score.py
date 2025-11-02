# modules/ats_score.py
from sentence_transformers import SentenceTransformer, util
import torch 

# load model once at module import time
model = SentenceTransformer('all-MiniLM-L6-v2')

def compute_ats_score(resume_text: str, jd_text: str) -> float:
    """
    Compute ATS (semantic similarity) score between a resume and a job description.
    Returns a percentage (0–100).
    """
    resume_text = resume_text.strip()
    jd_text = id_text.strip()
    emb1 = model.encode(resume_text, convert_to_tensor=True)
    emb2 = model.encode(jd_text, convert_to_tensor=True)
    score = util.cos_sim(emb1, emb2).item() * 100
    return round(score, 2)
