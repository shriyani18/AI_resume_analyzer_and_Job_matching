# utils/assets.py
import streamlit as st
import os

CSS = """
/* Basic clean, modern card-like look */
body { background-color: #f8fafc; }
.stApp { background-color: #f8fafc; }
h1, h2, h3 { color: #0f172a; }
[data-testid="stSidebar"] { background-color: #ffffffcc; }

.card {
  background: white;
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 6px 18px rgba(14,30,37,0.06);
  margin-bottom: 12px;
}

.btn-row {
  display:flex;
  gap:8px;
}
"""

def inject_css():
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
