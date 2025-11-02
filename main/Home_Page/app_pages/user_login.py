# pages/user_login.py
import streamlit as st
from utils import auth

def render(navigate):
    st.header("User Login")
    st.write("Log in with your username and password (demo credentials below).")

    st.markdown("**Demo user credentials:** `user1` / `password123`")

    with st.form("user_login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

    if submit:
        ok = auth.login(username, password, role="user")
        if ok:
            st.session_state.flash = f"Welcome, {username}!"
            navigate("user_dashboard")
        else:
            st.error("Invalid credentials for user. Please try again.")
            # keep on the same page
