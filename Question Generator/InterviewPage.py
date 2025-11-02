import streamlit as st
import docx2txt
import PyPDF2
from QuestionGenerator import QuestionGenerator

# -------------------- Page Config --------------------
st.set_page_config(page_title="AI Interview Question Generator", layout="wide")

# -------------------- UI --------------------
st.title("🎯 AI Interview Question Generator")
st.markdown("""
Upload your resume to generate **personalized interview questions**
based on your technical and behavioral profile.
""")

# Sidebar settings
st.sidebar.header("Settings")
num_questions = st.sidebar.slider("Number of questions", 5, 15, 8)

# -------------------- File Upload --------------------
uploaded_file = st.file_uploader("📄 Upload your Resume", type=["pdf", "docx", "txt"])

if uploaded_file:
    st.success(f"✅ {uploaded_file.name} uploaded successfully!")

    try:
        with st.spinner("Extracting text from resume..."):
            resume_text = ""

            # Extract text based on file type
            if uploaded_file.name.endswith(".pdf"):
                reader = PyPDF2.PdfReader(uploaded_file)
                resume_text = "\n".join([page.extract_text() or "" for page in reader.pages])
            elif uploaded_file.name.endswith(".docx"):
                resume_text = docx2txt.process(uploaded_file)
            else:
                resume_text = uploaded_file.read().decode("utf-8", errors="ignore")

        if not resume_text.strip():
            st.error("❌ Could not extract text. Try a text-based PDF or DOCX.")
        else:
            with st.spinner("Generating interview questions using Gemini..."):
                qgen = QuestionGenerator()
                questions = qgen.generate_questions(resume_text, num_questions=num_questions)

            # -------------------- Output --------------------
            st.markdown("---")
            st.subheader("🧠 Generated Interview Questions")
            for i, q in enumerate(questions, 1):
                st.markdown(f"**Q{i}.** {q}")

    except Exception as e:
        st.error(f"Error processing file: {e}")
else:
    st.info("Please upload a resume file to begin.")

st.markdown("---")
st.caption("Powered by Gemini AI – Personalized Interview Preparation Assistant.")
