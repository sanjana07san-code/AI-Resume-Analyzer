import streamlit as st
import pandas as pd
from PyPDF2 import PdfReader

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

skills_df = pd.read_csv("skills.csv")
skills_list = skills_df["skill"].tolist()

if uploaded_file is not None:

    pdf_reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in pdf_reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

    lines = resume_text.split("\n")

    if len(lines) > 0:
        candidate_name = lines[0]

        st.subheader("Candidate Name")
        st.success(candidate_name)

    st.subheader("Resume Text")
    st.write(resume_text)

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    st.subheader("Detected Skills")

    for skill in found_skills:
        st.success(skill)

    st.subheader("Total Skills Found")
    st.success(len(found_skills))

    ats_score = (len(found_skills) / len(skills_list)) * 100

    st.subheader("ATS Score")
    st.progress(int(ats_score))
    st.success(f"{ats_score:.2f}%")

    missing_skills = list(set(skills_list) - set(found_skills))

    st.subheader("Missing Skills")

    for skill in missing_skills:
        st.warning(skill)

    if "Python" in found_skills and "SQL" in found_skills:
        role = "Data Analyst"
    elif "Machine Learning" in found_skills:
        role = "AI/ML Engineer"
    elif "Java" in found_skills:
        role = "Software Developer"
    else:
        role = "General IT Role"

    st.subheader("Recommended Role")
    st.info(role)