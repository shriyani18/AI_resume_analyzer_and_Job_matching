import streamlit as st
from app_pages import home, user_login, recruiter_login, user_dashboard, recruiter_dashboard
from utils import auth

# --- App config ---
st.set_page_config(page_title="AI Resume Analyzer & Job Matching", layout="wide")

# --- Initialize session state ---
if "initialized" not in st.session_state:
    st.session_state.initialized = True
    st.session_state.current_page = "home"
    st.session_state.authenticated = False
    st.session_state.username = None
    st.session_state.role = None
    st.session_state.flash = None

# --- Navigation helper ---
def navigate(page_name: str):
    st.session_state.current_page = page_name
    st.rerun()

# --- Sidebar (Left navigation only) ---
with st.sidebar:

    if st.button("🏠 Home", use_container_width=True):
        navigate("home")

    if st.button("👤 User Login", use_container_width=True):
        navigate("user_login")

    if st.button("💼 Recruiter Login", use_container_width=True):
        navigate("recruiter_login")

    st.divider()

    # Show logout if logged in
    if st.session_state.get("authenticated", False):
        st.write(f"**Logged in as:** {st.session_state.username}")
        if st.button("🚪 Log out", use_container_width=True):
            auth.logout()
            st.rerun()

# --- Flash message (success notification) ---
if st.session_state.get("flash"):
    st.success(st.session_state.flash)
    st.session_state.flash = None

# --- Routing (decides which page to display) ---
page = st.session_state.get("current_page", "home")

if page == "home":
    home.render(navigate=navigate)

elif page == "user_login":
    user_login.render(navigate=navigate)

elif page == "recruiter_login":
    recruiter_login.render(navigate=navigate)

elif page == "user_dashboard":
    # Only accessible if logged in as user
    if st.session_state.get("authenticated") and st.session_state.get("role") == "user":
        user_dashboard.render(navigate=navigate)
    else:
        st.warning("Please log in as a user.")
        navigate("user_login")

elif page == "recruiter_dashboard":
    # Only accessible if logged in as recruiter
    if st.session_state.get("authenticated") and st.session_state.get("role") == "recruiter":
        recruiter_dashboard.render(navigate=navigate)
    else:
        st.warning("Please log in as a recruiter.")
        navigate("recruiter_login")

else:
    st.error("Unknown page.")
