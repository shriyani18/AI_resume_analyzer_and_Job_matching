# pages/recruiter_dashboard.py
import streamlit as st

def render(navigate):
    st.title("Recruiter Dashboard")
    st.write(f"Signed in as: **{st.session_state.username}** (Recruiter)")

    st.write("Recruiter tools:")

    col1, col2 = st.columns([2, 1])
    with col1:
        st.header("Sort Bulk Resumes")
        st.write("Upload a zip or CSV of resumes for sorting by ATS score, skills, or custom filters.")
        if st.button("Go to Bulk Resume Sort (placeholder)"):
            st.info("This would route to the bulk sorting module (placeholder).")
    with col2:
        st.header("Quick Filters")
        st.write("Filter by experience, skills, location, or score.")

    st.write("---")
    st.write("Note: connect your resume-sorting module to the button above when integrating.")
