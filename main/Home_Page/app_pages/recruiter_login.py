# pages/recruiter_login.py
import streamlit as st
from utils import auth

def render(navigate):
    st.header("Recruiter Login")
    st.write("Recruiter access for bulk resume management.")

    st.markdown("**Demo recruiter credentials:** `recruiter1` / `recpass123`")

    with st.form("recruiter_login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

    if submit:
        ok = auth.login(username, password, role="recruiter")
        if ok:
            st.session_state.flash = f"Welcome, {username} (Recruiter)!"
            navigate("recruiter_dashboard")
        else:
            st.error("Invalid recruiter credentials. Please try again.")
