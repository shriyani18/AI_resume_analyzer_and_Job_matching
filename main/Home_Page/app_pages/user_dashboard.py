# pages/user_dashboard.py
import streamlit as st

def _card(title: str, desc: str, action_label: str, on_click):
    container = st.container()
    with container:
        st.markdown(f"### {title}")
        st.write(desc)
        if st.button(action_label, key=title):
            on_click()

def render(navigate):
    st.title("User Dashboard")
    st.write(f"Signed in as: **{st.session_state.username}**")

    st.write("Choose an option below:")

    cols = st.columns(3)
    with cols[0]:
        if st.button("ATS Score Calculation"):
            # replace navigation with your internal page/module later
            st.info("Navigate to ATS Score Calculation module (placeholder).")
            # here you would call navigate("ats_module") or open modal
    with cols[1]:
        if st.button("Find Jobs (by position)"):
            st.info("Navigate to Job Search module (placeholder).")
    with cols[2]:
        if st.button("Interview Question Generation"):
            st.info("Navigate to Interview Question Generation module (placeholder).")

    st.write("---")
    st.write("If you want to log out, use the button in the top right.")
