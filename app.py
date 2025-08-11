import streamlit as st
import os
from parser import parse_resume
from matcher import match_resume_to_job
from utils import load_job_description

st.title("🧠 AI Resume Screening System")

uploaded_files = st.file_uploader("Upload Resumes", accept_multiple_files=True)
job_description = st.text_area("Paste Job Description", load_job_description(), height=200)

if st.button("Screen Resumes"):
    results = []
    for file in uploaded_files:
        with open(f"temp_{file.name}", "wb") as f:
            f.write(file.read())
        resume_text = parse_resume(f"temp_{file.name}")
        score = match_resume_to_job(resume_text, job_description)
        results.append((file.name, score))
        os.remove(f"temp_{file.name}")

    sorted_results = sorted(results, key=lambda x: x[1], reverse=True)

    st.subheader("📊 Results")
    for name, score in sorted_results:
        st.write(f"**{name}** — Match Score: {score}%")
