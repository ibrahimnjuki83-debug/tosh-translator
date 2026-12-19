# tosh-translator
next level language docx,pdf translator
# Tosh Translator

AI-powered document translator. Upload a PDF or DOCX, pick a target language
(including Swahili), and download the translated file. Built for Render's free tier.

## Features
- PDF and DOCX upload
- Swahili and 7+ other languages
- Async translation with live progress
- Clean, modern Gradio UI

## Local Development
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python app.py