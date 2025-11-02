# utils/auth.py
import streamlit as st

# Demo credential store (replace with secure storage / DB when integrating)
_USERS = {
    # username: (password, role)
    "user1": ("password123", "user"),
    "user2": ("password123", "user"),
    "recruiter1": ("recpass123", "recruiter"),
    "recruiter2": ("recpass123", "recruiter"),
}

def login(username: str, password: str, role: str):
    """
    Basic authentication against the in-memory _USERS dict.
    On success, sets session_state authenticated fields.
    """
    if not username or not password:
        return False
    entry = _USERS.get(username)
    if not entry:
        return False
    stored_password, stored_role = entry
    if password == stored_password and stored_role == role:
        st.session_state.authenticated = True
        st.session_state.username = username
        st.session_state.role = role
        return True
    return False

def logout():
    keys = ["authenticated", "username", "role"]
    for k in keys:
        if k in st.session_state:
            del st.session_state[k]
    st.session_state.current_page = "home"
    st.session_state.flash = "Logged out successfully."
