import streamlit as st
from PyPDF2 import PdfReader
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.sidebar.title("📌 Navigation")
st.sidebar.write("AI Resume Analyzer Dashboard")

st.title("🤖 AI Resume Analyzer")

st.markdown("### Upload your resume and compare it with job requirements")

uploaded_file = st.file_uploader("📄 Upload Resume PDF", type=["pdf"])

job_description = st.text_area("📝 Paste Job Description")

skills = [
    "python",
    "java",
    "c",
    "c++",
    "html",
    "css",
    "javascript",
    "sql",
    "mysql",
    "mongodb",
    "react",
    "nodejs",
    "machine learning",
    "data science",
    "artificial intelligence",
    "communication",
    "teamwork",
    "leadership",
    "problem solving",
    "django",
    "flask",
    "streamlit",
    "git",
    "github"
]

if uploaded_file is not None:

    pdf_reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in pdf_reader.pages:
        resume_text += page.extract_text()

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    matched_skills = []
    missing_skills = []

    for skill in skills:

        if skill in resume_text and skill in job_description:
            matched_skills.append(skill)

        elif skill in job_description:
            missing_skills.append(skill)

    total_required = len(matched_skills) + len(missing_skills)

    if total_required > 0:
        score = int((len(matched_skills) / total_required) * 100)
    else:
        score = 0

    st.success("✅ Resume Analyzed Successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Resume Match Score")
        st.progress(score)
        st.info(f"Your Resume Match Score is: {score}%")

    with col2:
        st.subheader("📈 Analysis Summary")
        st.write(f"Matched Skills: {len(matched_skills)}")
        st.write(f"Missing Skills: {len(missing_skills)}")

    st.subheader("📉 Skill Analysis Chart")

    labels = ['Matched Skills', 'Missing Skills']
    values = [len(matched_skills), len(missing_skills)]

    fig, ax = plt.subplots()

    ax.pie(values, labels=labels, autopct='%1.1f%%')

    st.pyplot(fig)

    st.subheader("✅ Matched Skills")

    if matched_skills:
        for skill in matched_skills:
            st.success(skill)

    st.subheader("❌ Missing Skills")

    if missing_skills:
        for skill in missing_skills:
            st.error(skill)

    st.subheader("💡 AI Suggestions")

    suggestions = ""

    if missing_skills:

        for skill in missing_skills:
            suggestion = f"You should learn {skill}"
            st.warning(suggestion)
            suggestions += suggestion + "\n"

    else:
        st.success("Excellent! Your resume matches the job description.")

    report = f"""
AI Resume Analyzer Report

Resume Match Score: {score}%

Matched Skills:
{matched_skills}

Missing Skills:
{missing_skills}

Suggestions:
{suggestions}
"""

    st.download_button(
        label="📥 Download Report",
        data=report,
        file_name="resume_report.txt",
        mime="text/plain"
    )