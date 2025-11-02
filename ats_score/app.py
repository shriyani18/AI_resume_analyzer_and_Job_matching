import streamlit as st
import os
from resume_extractor import process_resume
from skill_extractor import extract_skills
from database import save_resume

st.set_page_config(page_title="AI Resume Analyzer & ATS", layout="centered")
st.title("🤖 Smart Resume & JD Skill Analyzer")

st.subheader("📄 Upload Resume")
uploaded_resume = st.file_uploader("Upload Resume", type=["pdf", "docx", "txt", "png", "jpg", "jpeg"])

st.subheader("💼 Upload Job Description")
uploaded_jd = st.file_uploader("Upload Job Description", type=["pdf", "docx", "txt"], key="jd")

def save_uploaded_file(uploaded_file, folder="uploads"):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, uploaded_file.name)
    with open(path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return path

if uploaded_resume:
    resume_path = save_uploaded_file(uploaded_resume)
    try:
        resume_data = process_resume(resume_path)
        resume_text = resume_data.get("raw_text", "")
        resume_skills = extract_skills(resume_text)

        save_resume(
            filename=uploaded_resume.name,
            name=resume_data.get("name", "Unknown"),
            email=resume_data.get("email", "Unknown"),
            phone=resume_data.get("phone", "Unknown"),
            skills=", ".join(resume_skills),
            sections=resume_data
        )

        st.success("✅ Resume processed!")
        st.write(f"**Extracted Resume Skills:** {', '.join(resume_skills) if resume_skills else 'None'}")

        if uploaded_jd:
            jd_path = save_uploaded_file(uploaded_jd)
            jd_data = process_resume(jd_path)
            jd_text = jd_data.get("raw_text", "")
            jd_skills = extract_skills(jd_text)

            st.success("💼 JD processed!")
            if not jd_skills:
                st.warning("⚠️ No skills detected in JD — please check if your skills.csv has related terms.")
                with st.expander("🔎 Preview extracted JD text"):
                    st.text_area("JD Text", jd_text[:2000])
            else:
                st.write(f"**Extracted JD Skills:** {', '.join(jd_skills)}")

                # ATS calculation
                matched = set(s.lower() for s in resume_skills) & set(s.lower() for s in jd_skills)
                missing = set(s.lower() for s in jd_skills) - set(s.lower() for s in resume_skills)
                ats_score = (len(matched) / len(jd_skills)) * 100 if jd_skills else 0

                st.markdown("---")
                st.metric(label="ATS Match Score", value=f"{ats_score:.2f}%")
                st.progress(int(ats_score))

                # Results
                st.markdown("### ✅ Matched Skills")
                st.markdown(", ".join(sorted(matched)) or "None")

                st.markdown("### ❌ Missing JD Skills")
                st.markdown(", ".join(sorted(missing)) or "None")

                # Suggestions
                if missing:
                    st.markdown("### 🧭 Courses to Learn Missing Skills")
                    for s in sorted(missing):
                        q = s.replace(" ", "%20")
                        st.markdown(f"- [{s.title()} on Coursera](https://www.coursera.org/search?query={q}) | [Udemy](https://www.udemy.com/courses/search/?q={q})")
                else:
                    st.success("Perfect! Your resume aligns with the job description.")
    except Exception as e:
        st.error(f"Error: {e}")
