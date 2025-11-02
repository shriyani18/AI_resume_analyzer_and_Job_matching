import streamlit as st
from io import BytesIO
import base64
from zipfile import ZipFile
import pandas as pd
import time

st.set_page_config(page_title="JobAlign - AI Resume Analyzer", layout="wide")

# ---------------------- Custom CSS ----------------------
custom_css = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

body {
    background-color: #000000;
}

/* Main text color = green, headings = sky blue */
.stApp, .css-1d391kg {
    color: #00FF00 !important;
    background-color: #000000 !important;
    font-family: 'Inter', Roboto, sans-serif !important;
}

/* Headings */
h1, h2, h3, h4, h5, h6 {
    color: #87CEEB !important; /* sky blue */
    font-weight: 700 !important;
}

/* Cards look */
.card {
    background: rgba(255,255,255,0.03);
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.6);
    margin-bottom: 12px;
}

.small-muted {
    color: #9be7ff !important;
}

.stButton>button {
    border-radius: 10px;
}

/* Sidebar tweaks */
[data-testid="stSidebar"] {
    background-color: #050505;
}

/* Make file uploader and text areas more visible */
.css-1r6slb0, .stFileUploader {
    background: rgba(255,255,255,0.01);
}

"""

st.markdown(f"<style>{custom_css}</style>", unsafe_allow_html=True)

# ---------------------- Helpers / Placeholder model functions ----------------------

def placeholder_parse_resume(file_bytes):
    """Pretend to parse resume and return skills, experience, summary. This is a placeholder for real NLP model."""
    # In real app: call your NLP pipeline here (resume parser, OCR for PDF, NER for skills)
    time.sleep(0.6)
    skills = ["Python", "Machine Learning", "Data Analysis", "SQL", "Git"]
    experience = "2 years in data analysis and internship in ML model building"
    summary = "Strong foundation in data pipelines, model prototyping, and visualization."
    formatting = ["Add section headings", "Shorten long paragraphs", "Use bullet points for achievements"]
    strengths = ["Problem solving", "Quick learner"]
    weaknesses = ["Public speaking - improve with practice"]
    return {
        "skills": skills,
        "experience": experience,
        "summary": summary,
        "formatting": formatting,
        "strengths": strengths,
        "weaknesses": weaknesses,
    }


def placeholder_job_recommendations(skills, top_n=5):
    """Pretend to return job recommendations based on skills."""
    jobs = [
        {"title": "Data Scientist", "company": "TechNova", "link": "https://apply.example.com/1", "score": 0.92},
        {"title": "Machine Learning Engineer", "company": "AICorp", "link": "https://apply.example.com/2", "score": 0.89},
        {"title": "Data Analyst", "company": "InsightWorks", "link": "https://apply.example.com/3", "score": 0.86},
        {"title": "Business Intelligence Engineer", "company": "Vizion", "link": "https://apply.example.com/4", "score": 0.81},
        {"title": "ML Research Intern", "company": "OpenLabs", "link": "https://apply.example.com/5", "score": 0.79},
    ]
    return jobs[:top_n]


def placeholder_generate_questions(skills, num=5):
    """Pretend to generate interview questions based on skills."""
    questions = [
        f"Explain a recent project where you used {skills[0]} to solve a problem.",
        "How do you handle imbalanced datasets in classification tasks?",
        "Describe the pipeline you would design to take a raw dataset into a deployed ML model.",
        "Explain bias-variance tradeoff with examples.",
        "How do you validate that your model will generalize to new data?",
    ]
    return questions[:num]


def rank_resumes_dummy(resume_texts, keywords, top_n=10):
    """Very naive ranking: count keyword matches."""
    scores = []
    for i, text in enumerate(resume_texts):
        score = sum(text.lower().count(k.lower()) for k in keywords)
        scores.append((i, score))
    scores.sort(key=lambda x: x[1], reverse=True)
    top = scores[:top_n]
    return top

# ---------------------- Login / Session ----------------------

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.user_name = ''

# ---------------------- Layout: Navigation ----------------------

def show_home():
    st.markdown("# JobAlign – AI Resume Analyzer & Job Recommendation System")
    st.markdown("""
    <div class='card'>
    <h3>Welcome 👋</h3>
    <p class='small-muted'>JobAlign helps users extract actionable insights from resumes, discover tailored job recommendations in real-time, and provides personalized interview questions to prepare effectively.</p>
    </div>
    """, unsafe_allow_html=True)

    # Feature cards
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 🧾 Resume Insights")
        st.markdown("- Skill extraction and tagging\n- Experience summarization\n- Formatting & ATS suggestions")
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 🔎 Job Recommendations")
        st.markdown("- Real-time matching using resume signals\n- Filter by location, salary, company\n- Save & apply links")
        st.markdown("</div>", unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 🎯 Interview Preparation")
        st.markdown("- Tailored technical & behavioral questions\n- Mock interview tips\n- Strength/weakness suggestions")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### How it works — interactive overview")
    with st.expander("Show me the flow 🔄", expanded=False):
        st.markdown("1. Upload your resume (PDF/DOC).\n2. We parse the content and extract skills & experience.\n3. Receive job matches and interview questions generated from extracted signals.\n4. Recruiters can upload bulk resumes and shortlist top candidates.")

    st.markdown("---")
    if st.button("Go to Login Page"):
        st.session_state.nav = 'Login'


def show_login():
    st.markdown("# Login")
    st.markdown("Choose your login type to continue.")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👤 User Login"):
            st.session_state.logged_in = True
            st.session_state.role = 'user'
            st.session_state.user_name = 'User'
    with col2:
        if st.button("🏢 Recruiter Login"):
            st.session_state.logged_in = True
            st.session_state.role = 'recruiter'
            st.session_state.user_name = 'Recruiter'

    st.markdown("---")
    st.markdown("_This is a demo UI — link this to your auth flow (OAuth / JWT / DB) to enable secure sign-in._")

# Default nav state
if 'nav' not in st.session_state:
    st.session_state.nav = 'Home'

# Top navigation (simple)
nav = st.sidebar.selectbox("Navigation", options=["Home", "Login", "About"])
st.session_state.nav = nav

if st.session_state.nav == 'Home':
    show_home()
elif st.session_state.nav == 'Login':
    show_login()
else:
    st.markdown("# About JobAlign")
    st.markdown("JobAlign is a modular demo UI for an AI Resume Analyzer and Job Recommendation system. Connect models and backends to enable full features.")

# ---------------------- After login - Dashboards ----------------------

if st.session_state.logged_in and st.session_state.role == 'user':
    st.markdown("---")
    st.markdown(f"## Welcome back, {st.session_state.user_name} 👋")
    left, right = st.columns([1,3])

    # Sidebar-like column on left (simulate persistent sidebar)
    with left:
        st.markdown("### Resume Metrics")
        st.info("Placeholder metrics will appear here after resume upload.")
        st.write("")
        st.markdown("**Job Search**")
        manual_query = st.text_input("Manual search (role / keywords)")
        auto_rec = st.checkbox("Use auto recommendations (based on resume skills)")
        st.markdown("**Interview Preparation**")
        q_count = st.slider("Number of questions to generate", min_value=3, max_value=12, value=5)

    with right:
        st.markdown("### Upload your resume")
        uploaded_file = st.file_uploader("Upload PDF or DOCX", type=["pdf", "docx", "doc"])

        if uploaded_file is not None:
            file_bytes = uploaded_file.read()
            st.success("Resume uploaded — parsing... (placeholder)")
            parsed = placeholder_parse_resume(file_bytes)

            # Display parsed results
            st.markdown("#### Parsed skills & summary")
            cols = st.columns([2,3])
            with cols[0]:
                st.markdown("**Skills**")
                for s in parsed['skills']:
                    st.markdown(f"- {s}")

            with cols[1]:
                st.markdown("**Experience**")
                st.write(parsed['experience'])
                st.markdown("**Summary**")
                st.write(parsed['summary'])

            st.markdown("#### Formatting suggestions & strengths/weaknesses")
            st.markdown("**Formatting Suggestions**")
            for f in parsed['formatting']:
                st.write(f"- {f}")
            st.markdown("**Strengths**")
            st.write(", ".join(parsed['strengths']))
            st.markdown("**Weaknesses**")
            st.write(", ".join(parsed['weaknesses']))

            # Placeholders for resume metrics in left column
            st.session_state.last_skills = parsed['skills']

            st.markdown("---")
            st.markdown("### Job Recommendations")
            top_n = st.selectbox("How many job cards to show?", options=[3,5,7], index=1)
            if manual_query:
                st.markdown(f"Showing jobs matching: **{manual_query}** (placeholder)")
                # In real world: call job search API
                recs = placeholder_job_recommendations(parsed['skills'], top_n)
            elif auto_rec:
                recs = placeholder_job_recommendations(parsed['skills'], top_n)
            else:
                recs = []

            if recs:
                for j in recs:
                    st.markdown(f"<div class='card'><h4>{j['title']} — <span class='small-muted'>{j['company']}</span></h4>", unsafe_allow_html=True)
                    st.markdown(f"<p>Match score: **{j['score']:.2f}**</p>", unsafe_allow_html=True)
                    st.markdown(f"<a href='{j['link']}' target='_blank'>Apply</a>")
                    st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.info("No recommendations to show — enable auto recommendations or enter search keywords.")

            st.markdown("---")
            with st.expander("Interview Questions (generated)", expanded=False):
                qs = placeholder_generate_questions(parsed['skills'], num=q_count)
                for i, q in enumerate(qs, 1):
                    st.markdown(f"**Q{i}.** {q}")

        else:
            st.info("Upload a resume to see personalized metrics, job recommendations and interview questions.")

    st.markdown("---")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.experimental_rerun()


if st.session_state.logged_in and st.session_state.role == 'recruiter':
    st.markdown("---")
    st.markdown(f"## Recruiter Dashboard — {st.session_state.user_name}")
    st.markdown("Upload multiple candidate resumes (PDF/DOCX) or upload a ZIP file containing resumes.")
    uploaded = st.file_uploader("Upload resumes (multiple) or a zip", type=["pdf", "docx", "doc", "zip"], accept_multiple_files=True)

    st.markdown("#### Shortlisting settings")
    top_n = st.number_input("Select top N resumes to shortlist", min_value=1, max_value=100, value=10)
    keywords = st.text_input("Enter keywords/skills to prioritize (comma separated)")

    if st.button("Process Resumes"):
        if not uploaded:
            st.error("Please upload at least one resume file or a ZIP.")
        else:
            st.info("Processing resumes (placeholder ranking)...")
            # Read uploaded files; if zip, read names and dummy text
            resume_texts = []
            file_names = []
            for f in uploaded:
                fname = f.name
                file_names.append(fname)
                if fname.endswith('.zip'):
                    try:
                        z = ZipFile(BytesIO(f.read()))
                        for name in z.namelist():
                            if name.lower().endswith(('.pdf', '.doc', '.docx', '.txt')):
                                try:
                                    data = z.read(name)
                                    resume_texts.append(data.decode('utf-8', errors='ignore'))
                                except Exception:
                                    resume_texts.append(name)
                    except Exception:
                        resume_texts.append(fname)
                else:
                    try:
                        data = f.read()
                        resume_texts.append(data.decode('utf-8', errors='ignore'))
                    except Exception:
                        resume_texts.append(fname)

            kw_list = [k.strip() for k in keywords.split(',') if k.strip()]
            ranked = rank_resumes_dummy(resume_texts, kw_list or ['python', 'machine learning'], top_n=top_n)

            st.markdown("### Shortlisted Resumes")
            if not ranked:
                st.info("No resumes found or unable to parse — this is a placeholder. Connect a resume parsing pipeline for production.")
            else:
                for idx, score in ranked:
                    name = file_names[idx] if idx < len(file_names) else f"Resume_{idx}"
                    st.markdown(f"<div class='card'><h4>{name} — <span class='small-muted'>Score: {score}</span></h4>", unsafe_allow_html=True)
                    st.markdown("<p>Preview / download placeholder</p>", unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    if st.button("Logout as Recruiter"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.experimental_rerun()


# ---------------------- Footer / Notes ----------------------
st.markdown("---")
st.markdown("<div style='text-align:center; color:#9be7ff;'>Demo UI — Replace placeholder functions with your resume parsing, recommendation and question-generation models.</div>", unsafe_allow_html=True)

# End of file
