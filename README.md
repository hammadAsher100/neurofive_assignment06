# Resume Copilot AI

A polished AI powered mini app that reviews a resume against a target job description and produces structured, actionable feedback.

## Problem
Applicants often have relevant experience but do not know how closely their resume matches a particular role. Resume Copilot identifies alignment, weak or missing keywords, priority improvements, stronger bullet wording, and interview talking points.

## Core flow
**Resume + Job Description → AI Analysis → Structured Feedback → Improved Resume Bullets**

1. Paste a resume
2. Paste a target job description
3. Select seniority
4. Click Analyze Resume
5. Review the structured results

## Advanced element
The app uses **Pydantic structured outputs** with the OpenAI API. The model is required to return a defined schema rather than unpredictable free form text.

## Stack
Python, Streamlit, OpenAI API, Pydantic, python-dotenv, pytest.

## Run locally
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
streamlit run run.py
```

Set `OPENAI_API_KEY` in `.env`.

## Test
```bash
pytest -q
```

## GitHub
```bash
git init
git add .
git commit -m "Build AI Resume Copilot capstone"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-resume-copilot.git
git push -u origin main
```

## Future improvements
PDF/DOCX upload, job URL ingestion, portfolio RAG, DOCX export, resume version history, evaluation datasets, authentication, deployment, and usage limits.

Never commit `.env` or API keys.
