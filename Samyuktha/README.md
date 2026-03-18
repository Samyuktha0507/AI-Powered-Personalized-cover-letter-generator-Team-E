# AI-Powered Cover Letter Generator and Interview Preparation Bot

An intelligent, heavily personalized toolkit for job seekers built on local LLMs and OCR. 
This Streamlit-based application assists users in generating highly professional cover letters, scoring resumes against Job Descriptions (ATS check), and conducting simulated AI mock interviews—all while keeping data locally processed using Ollama.

## Features

- **Cover Letter Generator:** Automatically drafts a professional, heavily tailored cover letter by extracting text from your resume and comparing it against the provided Job Description.
- **ATS Match Score:** Acts as an Applicant Tracking System. It scores your resume, identifies missing keywords, and gives actionable advice to bypass ATS bots.
- **Simulated Interview Prep:** Conducts a technical and behavioral mock interview step-by-step. The AI asks a single question, evaluates your typed response, and gives constructive feedback before moving on! 
- **Robust Local OCR:** Upload your resume or job descriptions in PDF, PNG, or JPG formats. The app uses PaddleOCR and PyMuPDF to extract and read document content, even supporting rotated document structures.
- **Saved Conversations:** Automatically saves your chat history locally, so you never lose the context of your generated cover letters or interview threads.

## Tech Stack

- **Frontend:** Streamlit 
- **AI Backend:** Ollama (Local Large Language Models)
- **Computer Vision / OCR:** PaddleOCR & PyMuPDF (fitz)
- **Other utilities:** Python, JSON, Numpy, Pillow, uuid

## Getting Started

### 1. Prerequisites

- **Python 3.10+**
- **Ollama**: Download and install Ollama from [ollama.com](https://ollama.com/).

### 2. Download an AI Model via Ollama

Open your terminal and pull a preferred local model. 
If your hardware is memory-constrained (less than 16GB RAM), it is highly recommended to use a lightweight model like `llama3.2:1b`.

```bash
ollama pull llama3.2:1b
```
**(Note: If using `llama3.2:1b`, ensure line 91 in `app.py` is updated to `model="llama3.2:1b"` instead of `gemma3:4b`)**.

### 3. Setup the Python Environment

Clone the repository and navigate to the project directory, then create a local environment:

```bash
# Create a virtual environment
python -m venv venv310

# Activate the virtual environment
# On Windows:
.\venv310\Scripts\activate
# On Mac/Linux:
source venv310/bin/activate

# Install the necessary dependencies
pip install -r requirements.txt
```

### 4. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The app will instantly launch in your default web browser (usually at `http://localhost:8501`).

## Usage

1. **Start a new chat**: Click on `+ New Chat` in the sidebar.
2. **Select Chat Mode**: Choose from dropdown: "Coverletter Generator", "ATS Match", or "Interview Prep".
3. **Upload Files**: Upload your resume document and optionally the job description (either as text or a file upload).
4. **Interact**: Type the required prompt ("Generate cover letter", "Analyze", "Start interview") into the chat input and watch the AI work directly on your local system! 

## Privacy

Since you are running an Ollama model directly on your local hardware instead of using external APIs (like OpenAI), your resume and job description information stay strictly private and isolated.
