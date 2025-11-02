import psycopg2
from psycopg2.extras import RealDictCursor
import os

# ------------------------
# DB Connection
# ------------------------
def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "resumes"),   # database name
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "shriyani"),
        port=os.getenv("DB_PORT", "5432")
    )

# ------------------------
# Initialize DB (create table if not exists)
# ------------------------
def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS resumes (
            id SERIAL PRIMARY KEY,
            filename TEXT,
            name TEXT,
            email TEXT,
            phone TEXT,
            skills TEXT,
            education TEXT,
            projects TEXT,
            experience TEXT,
            achievements TEXT,
            certifications TEXT,
            full_text TEXT
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

# ------------------------
# Save Resume
# ------------------------
def save_resume(filename, name, email, phone, skills, sections):
    """
    sections = dict returned by process_resume
    {
      "education": "...",
      "projects": "...",
      "experience": "...",
      "achievements": "...",
      "certifications": "...",
      "raw_text": "..."
    }
    """

    education = sections.get("education") or ""
    projects = sections.get("projects") or ""
    experience = sections.get("experience") or ""
    achievements = sections.get("achievements") or ""
    certifications = sections.get("certifications") or ""
    raw_text = sections.get("raw_text") or ""

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO resumes 
        (filename, name, email, phone, skills, education, projects, experience, achievements, certifications, full_text) 
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            filename,
            name or "Unknown",
            email or "Unknown",
            phone or "Unknown",
            skills or "",
            education,
            projects,
            experience,
            achievements,
            certifications,
            raw_text
        )
    )

    conn.commit()
    cur.close()
    conn.close()

# ------------------------
# Run directly to init DB
# ------------------------
if __name__ == "__main__":
    init_db()
    print("✅ Database initialized successfully!")
