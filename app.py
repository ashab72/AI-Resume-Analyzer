
import streamlit as st
import fitz

# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Website heading
st.title("📄 AI Resume Analyzer")
st.write("Analyze your resume with Artificial Intelligence")

st.divider()

# Job role
st.subheader("1. Enter Your Job Details")

job_role = st.text_input(
    "Target Job Role",
    placeholder="Example: Python Developer"
)

job_description = st.text_area(
    "Job Description",
    placeholder="Paste the job description here..."
)

st.divider()

# Resume upload
st.subheader("2. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    # Extract text from PDF
    pdf_document = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    resume_text = ""

    for page in pdf_document:
        resume_text += page.get_text()

    st.subheader("3. Extracted Resume Text")

    if resume_text.strip():
        st.text_area(
            "Your Resume Content",
            resume_text,
            height=250
        )
    else:
        st.warning(
            "No text found. Please upload a text-based PDF."
        )

    st.info("Next: AI-powered resume analysis!")

else:
    st.info("Please upload your PDF resume to continue.")
