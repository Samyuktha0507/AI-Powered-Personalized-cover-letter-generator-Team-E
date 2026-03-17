import streamlit as st
from paddleocr import PaddleOCR
from PIL import Image
import numpy as np
import PyPDF2
import re
import uuid
import ollama

st.set_page_config(page_title="AI Career Assistant", layout="wide")

# ---------------- OCR ----------------
@st.cache_resource
def load_ocr():
    return PaddleOCR(use_angle_cls=True, lang="en")

ocr = load_ocr()

# ---------------- TEXT EXTRACTION ----------------

def extract_pdf_text(uploaded_file):

    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + "\n"

    return text


def extract_image_text(uploaded_image):

    image = Image.open(uploaded_image).convert("RGB")
    image_np = np.array(image)

    result = ocr.ocr(image_np)

    extracted_text = ""

    if result and result[0]:
        for line in result[0]:
            extracted_text += line[1][0] + " "

    return extracted_text


def extract_text_file(uploaded_file):
    return uploaded_file.read().decode("utf-8")


def extract_text(uploaded_file):

    if uploaded_file.type == "application/pdf":
        return extract_pdf_text(uploaded_file)

    elif "image" in uploaded_file.type:
        return extract_image_text(uploaded_file)

    elif "text" in uploaded_file.type:
        return extract_text_file(uploaded_file)

    return ""

# ---------------- SESSION STATE ----------------

if "chats" not in st.session_state:
    st.session_state.chats = {}

if "current_chat" not in st.session_state:
    chat_id = str(uuid.uuid4())
    st.session_state.current_chat = chat_id
    st.session_state.chats[chat_id] = []

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("Chat History")

    mode = st.selectbox(
        "Select Mode",
        ["Cover Letter Generator", "Interview Preparation"]
    )

    if st.button("New Chat"):
        new_chat_id = str(uuid.uuid4())
        st.session_state.current_chat = new_chat_id
        st.session_state.chats[new_chat_id] = []

# =====================================================
# COVER LETTER GENERATOR
# =====================================================

if mode == "Cover Letter Generator":

    st.title("Personalized Cover Letter Generator")

    resume_file = st.file_uploader(
        "Upload Resume (PDF / Image / TXT)",
        type=["pdf","png","jpg","jpeg","txt"]
    )

    jd_file = st.file_uploader(
        "Upload Job Description",
        type=["png","jpg","jpeg","txt"]
    )

    def extract_name(resume_text):

        lines = resume_text.split("\n")

        for line in lines[:5]:
            line = line.strip()

            if re.match(r'^[A-Z][a-zA-Z\s]{2,40}$', line):
                return line

        return "Applicant"


    def calculate_match(resume_text, jd_text):

        resume_words = set(re.findall(r'\w+', resume_text.lower()))
        jd_words = set(re.findall(r'\w+', jd_text.lower()))

        common = resume_words.intersection(jd_words)

        score = (len(common)/len(jd_words))*100 if jd_words else 0

        return round(score,2), common


    def generate_cover_letter(resume_text, jd_text, match_score, common):

        name = extract_name(resume_text)

        skills = [word for word in common if len(word)>3][:8]
        skills_text = ", ".join(skills)

        letter = f"""
Dear Hiring Manager,

My name is {name}. I am interested in the role described in your job posting.

Based on resume and job description analysis, I have experience in:
{skills_text}

My resume-job match score is {match_score}% which reflects alignment between my skills and your requirements.

I am eager to contribute my skills and grow professionally in your organization.

Thank you for your consideration.

Sincerely,
{name}
"""
        return letter


    if resume_file and jd_file:

        st.info("Processing...")

        resume_text = extract_text(resume_file)
        jd_text = extract_text(jd_file)

        score, common = calculate_match(resume_text, jd_text)

        cover_letter = generate_cover_letter(
            resume_text, jd_text, score, common
        )

        st.success(f"Match Score: {score}%")

        st.text_area("Generated Cover Letter", cover_letter, height=400)

# =====================================================
# INTERVIEW PREPARATION
# =====================================================

elif mode == "Interview Preparation":

    st.title("Interview Preparation Assistant")

    study_file = st.file_uploader(
        "Upload Study Material",
        type=["pdf","png","jpg","jpeg","txt"]
    )

    if study_file:

        st.info("Extracting content...")

        text = extract_text(study_file)

        text = re.sub(r'\s+', ' ', text)

        # -------- SUMMARY --------

        st.subheader("Summary")

        prompt = f"""
Summarize the following study material in simple words.

{text[:4000]}
"""

        response = ollama.chat(
            model="llama3",
            messages=[{"role":"user","content":prompt}]
        )

        summary = response["message"]["content"]

        st.write(summary)

        # -------- INTERVIEW QUESTIONS --------

        st.subheader("Interview Questions with Answers")

        q_prompt = f"""
Generate 5 interview questions with answers from the study material below.

{text[:4000]}
"""

        response = ollama.chat(
            model="llama3",
            messages=[{"role":"user","content":q_prompt}]
        )

        qa = response["message"]["content"]

        st.write(qa)

        # -------- USER QUESTION --------

        st.subheader("Ask Your Own Question")

        user_question = st.text_input(
            "Type your question from the study material"
        )

        if st.button("Get Answer"):

            if user_question:

                prompt = f"""
Use the study material to answer the question.

Study Material:
{text[:4000]}

Question:
{user_question}

Answer clearly in 3-4 sentences.
"""

                response = ollama.chat(
                    model="llama3",
                    messages=[{"role":"user","content":prompt}]
                )

                answer = response["message"]["content"]

                st.markdown("### Answer")
                st.write(answer)

            else:
                st.warning("Please type a question.")
