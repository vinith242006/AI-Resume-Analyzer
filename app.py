import os
import PyPDF2
import streamlit as st
from dotenv import load_dotenv
from google import genai

# -------------------------
# Load API Key
# -------------------------
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("GOOGLE_API_KEY not found in .env file.")
    st.stop()

client = genai.Client(api_key=API_KEY)

# -------------------------
# Page Settings
# -------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and paste the job description.")

# -------------------------
# Upload Resume
# -------------------------
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

resume_text = ""

if uploaded_file:
    reader = PyPDF2.PdfReader(uploaded_file)

    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

    st.success("Resume uploaded successfully!")

# -------------------------
# Analyze
# -------------------------
if st.button("Analyze Resume"):

    if not uploaded_file:
        st.warning("Please upload a resume.")
        st.stop()

    if not job_description.strip():
        st.warning("Please paste a Job Description.")
        st.stop()

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the following resume against the given Job Description.

Resume:
{resume_text}

Job Description:
{job_description}

Return the answer using Markdown.

# ATS Score (0-100)

# Resume Match Percentage

# Technical Skills Found

# Missing Skills

# Strengths

# Weaknesses

# Grammar Suggestions

# Formatting Suggestions

# Projects Improvement

# Recommended Certifications

# Interview Readiness

# Final Recommendation
"""

    with st.spinner("Analyzing Resume..."):

        try:

            response = client.models.generate_content(
                model="gemini-flash-latest",
                contents=prompt
            )

            st.success("Analysis Completed!")

            st.markdown(response.text)

        except Exception as e:
            st.error(str(e))