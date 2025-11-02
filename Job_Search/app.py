# app.py
import streamlit as st
from datetime import datetime
from typing import List, Dict
import time
import threading

# Import scrapers & database functions
from linkedin_scraper import scrape_linkedin
import db_utils
from companies import get_featured_companies
from suggestions import JOB_SUGGESTIONS, LOCATION_SUGGESTIONS

# ------------------- Streamlit Page Config -------------------
st.set_page_config(page_title="Smart Job Search Portal", layout="wide")
st.title("💼 Smart Job Search Portal")

# ------------------- Sidebar Filters -------------------
st.sidebar.header("Job Filters")
job_title = st.sidebar.selectbox(
    "Select Job Title", [job["text"] for job in JOB_SUGGESTIONS]
)
location = st.sidebar.selectbox(
    "Select Location", [loc["text"] for loc in LOCATION_SUGGESTIONS]
)
refresh_interval = st.sidebar.slider("Auto Refresh (seconds)", 30, 600, 60)

# ------------------- Helper Functions -------------------
def display_jobs(jobs: List[Dict]):
    """Display jobs in Streamlit cards"""
    if not jobs:
        st.warning("No jobs found.")
        return
    for job in jobs:
        st.markdown(
            f"""
        <div style='border:1px solid #333; border-radius:10px; padding:1rem; margin-bottom:10px; background:#1b1b1b;'>
            <h4 style='color:#00bfff'>{job.get('title')}</h4>
            <p><b>Company:</b> {job.get('company')}</p>
            <p><b>Location:</b> {job.get('location')}</p>
            <p><b>Posted:</b> {job.get('posted')}</p>
            <p><b>Source:</b> {job.get('source')}</p>
            <a href='{job.get('url')}' target='_blank'>Apply Here</a>
        </div>
        """,
            unsafe_allow_html=True,
        )


def fetch_and_store():
    """Scrape LinkedIn and save jobs to DB"""
    jobs = scrape_linkedin(job_title, location)
    if jobs:
        db_utils.save_jobs(jobs)
    return jobs


# ------------------- Main UI -------------------
tabs = st.tabs(["📋 Latest Jobs", "💼 Live LinkedIn Scraper", "🏢 Featured Companies"])

# ----------- Tab 1: Latest Jobs from DB -----------
with tabs[0]:
    st.subheader("🕒 Latest Jobs (from Database)")
    jobs = db_utils.get_latest_jobs(limit=50)
    display_jobs(jobs)

# ----------- Tab 2: Live LinkedIn Scraper -----------
with tabs[1]:
    st.subheader("🔍 Live LinkedIn Job Search")
    if st.button("Scrape LinkedIn Now"):
        with st.spinner("Scraping LinkedIn... This may take a few moments ⏳"):
            jobs = fetch_and_store()
            if jobs:
                st.success(f"✅ Scraped {len(jobs)} jobs from LinkedIn")
            else:
                st.warning("No jobs found.")
            display_jobs(jobs)

    st.info("⚠️ LinkedIn scraping may be slow and is subject to rate limits.")

# ----------- Tab 3: Featured Companies -----------
with tabs[2]:
    st.subheader("🏢 Featured Companies")
    companies = get_featured_companies()
    for c in companies:
        st.markdown(
            f"""
        <div style='padding:1rem; background:#111; border-radius:10px; margin-bottom:10px'>
            <b style='font-size:1.1rem'>{c['name']}</b> - {c['description']}<br>
            <a href='{c['careers_url']}' target='_blank'>View Careers →</a>
        </div>
        """,
            unsafe_allow_html=True,
        )

# ------------------- Auto-Refresh Mechanism -------------------
def auto_refresh():
    while True:
        time.sleep(refresh_interval)
        st.rerun()


if st.sidebar.checkbox("Enable Auto Refresh"):
    threading.Thread(target=auto_refresh, daemon=True).start()
