import streamlit as st
import requests
from pypdf import PdfReader
from docx import Document
import io
import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes


# Tesseract path (Windows)

# Ensure Tesseract is installed at this path or update accordingly
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# Page config

st.set_page_config(
    page_title="AI Career Assistant Pro",
    page_icon="🤖",
    layout="wide"
)


# Utility Function
def query_ollama(messages, model="llama3"):
    url = "http://localhost:11434/api/generate"
    prompt = ""
    for m in messages:
        role = m['role'].upper()
        prompt += f"{role}: {m['content']}\n"

    payload = {"model": model, "prompt": prompt, "stream": False}

    try:
        r = requests.post(url, json=payload, timeout=300)
        r.raise_for_status()
        return r.json()["response"]
    except Exception as e:
        return f"Ollama error: {e}. Ensure Ollama is running locally."

def extract_text(file):
    try:
        if file.type == "application/pdf":
            data = file.read()
            reader = PdfReader(io.BytesIO(data))
            text = ""
            for p in reader.pages:
                if p.extract_text():
                    text += p.extract_text() + "\n"
            if text.strip():
                return text
            # Fallback to OCR if PDF is scanned/image-based
            images = convert_from_bytes(data)
            return "".join(pytesseract.image_to_string(i) for i in images)
        elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            doc = Document(io.BytesIO(file.read()))
            return "\n".join(p.text for p in doc.paragraphs)
        elif file.type.startswith("image/"):
            return pytesseract.image_to_string(Image.open(file))
        elif file.type == "text/plain":
            return file.read().decode("utf-8")
    except Exception as e:
        return f"Extraction error: {e}"
    return ""

    st.info("💡 **Note:** Plain text files are best for ATS (Applicant Tracking Systems) to ensure your formatting doesn't get scrambled.")
