# core/db.py
from sqlalchemy import create_engine, Column, String, Integer, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()
engine = create_engine("sqlite:///jobs.db")
SessionLocal = sessionmaker(bind=engine)

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    company = Column(String)
    location = Column(String)
    posted = Column(String)
    url = Column(String, unique=True)
    source = Column(String)
    scraped_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine)

def upsert_jobs(session, jobs):
    count = 0
    for j in jobs:
        exists = session.query(Job).filter_by(url=j["url"]).first()
        if not exists:
            job = Job(
                title=j.get("title"),
                company=j.get("company"),
                location=j.get("location"),
                posted=j.get("posted"),
                url=j.get("url"),
                source=j.get("source"),
                scraped_at=datetime.utcnow()
            )
            session.add(job)
            count += 1
    session.commit()
    return count
