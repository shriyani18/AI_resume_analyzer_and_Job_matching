# db_utils.py
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT", "5432")


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id SERIAL PRIMARY KEY,
            title VARCHAR(255),
            company VARCHAR(255),
            location VARCHAR(255),
            url TEXT UNIQUE,
            posted_at TIMESTAMP,
            source VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cur.close()
    conn.close()
    print("✅ Jobs table initialized successfully!")


def save_jobs(jobs):
    conn = get_connection()
    cur = conn.cursor()
    for job in jobs:
        try:
            cur.execute("""
                INSERT INTO jobs (title, company, location, url, posted_at, source)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (url) DO NOTHING
            """, (
                job.get("title"),
                job.get("company"),
                job.get("location"),
                job.get("url"),
                job.get("posted"),
                job.get("source", "LinkedIn")
            ))
        except Exception as e:
            print(f"Error saving job: {e}")
    conn.commit()
    cur.close()
    conn.close()


def get_latest_jobs(limit=20):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT title, company, location, url, posted_at, source, created_at
        FROM jobs
        ORDER BY created_at DESC
        LIMIT %s
    """, (limit,))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


if __name__ == "__main__":
    init_db()
