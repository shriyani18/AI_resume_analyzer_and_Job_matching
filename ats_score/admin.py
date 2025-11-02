# admin.py
import streamlit as st
import pandas as pd
from database import fetch_all_resumes, init_db

st.set_page_config(page_title="Admin Dashboard", layout="wide")
st.title("👨‍💼 Admin Dashboard - Resume Database")

# ensure table exists
init_db()

rows = fetch_all_resumes()

if not rows:
    st.info("No resumes found in the database yet.")
else:
    df = pd.DataFrame(rows)
    st.subheader("📋 All Resumes")
    show_cols = [c for c in ["id","filename","name","email","phone","skills"] if c in df.columns]
    st.dataframe(df[show_cols], use_container_width=True)

    st.subheader("🔍 Detailed View")
    for _, r in df.iterrows():
        with st.expander(f"📄 {r.get('filename','')} (ID: {r.get('id','')})"):
            st.write("**Name:**", r.get("name",""))
            st.write("**Email:**", r.get("email",""))
            st.write("**Phone:**", r.get("phone",""))
            st.write("**Skills:**", r.get("skills",""))
            st.write("**Education:**", r.get("education",""))
            st.write("**Projects:**", r.get("projects",""))
            st.write("**Experience:**", r.get("experience",""))
            with st.expander("📜 Full Raw Text"):
                st.text(r.get("raw_text",""))
