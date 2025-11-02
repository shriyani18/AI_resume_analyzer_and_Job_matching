import streamlit as st
import os
import tempfile
from concurrent.futures import ThreadPoolExecutor

# Import from your modules
from modules.utils import unzip_resumes, extract_text   # ✅ Added extract_text
from modules.parser import parse_resume
from modules.ats_score import compute_ats_score
from modules.dashboard import show_dashboard

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="AI Resume Analyzer - Recruiter Dashboard", layout="wide")
st.title("📊 Recruiter Resume Screening Dashboard")

st.markdown(
    """
    Upload multiple resumes (ZIP of PDF/DOCX) and a job description.  
    The system will parse each resume, compute an ATS score (semantic similarity to the JD),  
    and display everything in a sortable dashboard.
    """
)

# Upload ZIP of resumes
zip_file = st.file_uploader("📂 Upload ZIP of Resumes", type=["zip"])

# Job description input
st.subheader("📝 Job Description")
jd_text = st.text_area("Paste the Job Description here")

jd_file = st.file_uploader("Or upload JD file (TXT only)", type=["txt"])
if jd_file is not None and jd_text.strip() == "":
    jd_text = jd_file.read().decode("utf-8", errors="ignore")

# -------------------------------
# Parse & Score Button
# -------------------------------
if st.button("🚀 Parse & Score"):
    if zip_file and jd_text.strip():
        # Create temporary folder for resumes
        with tempfile.TemporaryDirectory() as temp_dir:
            unzip_resumes(zip_file, temp_dir)
            resume_files = [os.path.join(temp_dir, f) for f in os.listdir(temp_dir) if f.endswith(('.pdf', '.docx'))]

            if not resume_files:
                st.error("No resumes found inside the ZIP file!")
            else:
                results = []
                total = len(resume_files)
                progress = st.progress(0)
                status_text = st.empty()

                # Function to process each resume
                def process_resume(file_path):
                    parsed = parse_resume(file_path)

                    # ✅ Extract readable text instead of binary bytes
                    text = extract_text(file_path)
                    if not text.strip():
                        text = " "

                    score = compute_ats_score(text, jd_text)
                    parsed["ATS Score"] = score
                    parsed["File Name"] = os.path.basename(file_path)
                    return parsed

                # Run in parallel with progress bar
                with ThreadPoolExecutor(max_workers=4) as executor:
                    futures = [executor.submit(process_resume, f) for f in resume_files]
                    for i, future in enumerate(futures):
                        result = future.result()
                        results.append(result)
                        progress.progress((i + 1) / total)
                        status_text.text(f"Processed {i+1}/{total} resumes...")

                progress.progress(1.0)
                status_text.text("✅ All resumes processed!")

                # Show dashboard
                show_dashboard(results)

    else:
        st.warning("⚠️ Please upload both resumes and a job description before proceeding.")
