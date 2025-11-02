# pages/home.py
import streamlit as st
from utils.assets import inject_css

def render(navigate):
    inject_css()
    st.title("AI Resume Analyzer & Job Matching")
    st.write(
        """
        **What this platform does**

        - Analyze resumes with AI to compute an ATS-compatible score.
        - Match candidates to suitable job openings.
        - Generate interview questions tailored to the candidate and role.
        """
    )

    st.write("---")

    col1, col2 = st.columns(2)
    with col1:
        st.header("For Job Seekers")
        st.write("Upload your resume, get an ATS score, find matched jobs, and practice interview Qs.")
        if st.button("User Login"):
            navigate("user_login")
    with col2:
        st.header("For Recruiters")
        st.write("Bulk resume sorting and quick candidate screening tools.")
        if st.button("Recruiter Login"):
            navigate("recruiter_login")

    st.write("")
    st.info("Tip: This is a frontend skeleton — ATS calculation, job search and sorting modules can be connected to the buttons on the user and recruiter dashboards.")
