import streamlit as st
from utils import extract_text_from_pdf, calculate_similarity

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description")

if uploaded_file and job_description:
    resume_text = extract_text_from_pdf(uploaded_file)
    match_score = calculate_similarity(resume_text, job_description)
    
    st.subheader("Match Score:")
    st.success(f"{match_score}% Match")
    
    if match_score > 70:
        st.write("Strong Match! 🎯")
    else:
        st.write("Consider improving skills mentioned in JD.")       #venv\Scripts\activate # streamlit run app.py