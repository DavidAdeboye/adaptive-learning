# Adaptive Learning — Local Streamlit + FastAPI (Ollama + Gemini)


This repo contains a Streamlit-first adaptive learning MVP using:
- FastAPI backend (`backend.py`) with local Ollama (`llama3.2:1b`) + optional Gemini grading
- Streamlit frontend (`app.py`) for teachers & students
- Background grading worker, spaced-repetition scheduler, CSV import/export, MCQ support


## Quick start (Windows / PowerShell)


1. Clone or copy this repo into a folder.
2. Install Python 3.10+ and pip.
3. (Optional) Create a venv:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1