# api/main.py
from fastapi import FastAPI, Query
from sqlalchemy.orm import Session
from core.db import SessionLocal, create_tables
from core.models import Job
from typing import List
from pydantic import BaseModel
from datetime import datetime, timedelta
import os

app = FastAPI()

class JobOut(BaseModel):
    id: int
    title: str
    company: str | None
    location: str | None
    salary: str | None
    posted: str | None
    url: str
    source: str
    created_at: datetime

@app.on_event("startup")
def startup():
    create_tables()

@app.get("/jobs/latest", response_model=List[JobOut])
def get_latest_jobs(minutes: int = Query(20, ge=1, le=1440), limit: int = 100):
    """
    Returns jobs added to DB in the last `minutes` minutes.
    """
    session: Session = SessionLocal()
    try:
        since = datetime.utcnow() - timedelta(minutes=minutes)
        q = session.query(Job).filter(Job.created_at >= since).order_by(Job.created_at.desc()).limit(limit)
        rows = q.all()
        return rows
    finally:
        session.close()
