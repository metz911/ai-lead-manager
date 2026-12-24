# \# LeadPilot: AI Lead Management System

# \*\*Demonstration project. All sample customers are fictional.\*\*

# 

# \## Features

# \- Enquiry form with validation and duplicate protection

# \- Hot, warm or cold analysis with Gemini, with a rule-based backup

# \- Dashboard with search, filters, status and analytics

# \- Editable follow-up drafts with human approval (no email is sent)

# \- Automated backend tests

# 

# \## Architecture

# ```mermaid

# flowchart LR

# &#x20; A\[React frontend] --> B\[FastAPI backend]

# &#x20; B --> C\[(SQLite)]

# &#x20; B --> D\[Gemini API]

# &#x20; B --> E\[Rule-based backup]

# ```

# 

# \## Installation (Windows Command Prompt)

# Requires Python and Node.js.

# 

# Backend, from the project folder:

# ```bat

# cd backend

# python -m venv .venv

# .venv\\Scripts\\python.exe -m pip install -r requirements.txt

# copy .env.example .env

# .venv\\Scripts\\python.exe -m app.seed

# .venv\\Scripts\\python.exe -m uvicorn app.main:app --reload

# ```

# 

# Frontend, in a second window from the project folder:

# ```bat

# cd frontend

# npm install

# node node\_modules\\vite\\bin\\vite.js

# ```

# Open http://localhost:5173

# 

# \## Using Gemini

# In `backend\\.env`, set `DEMO\_MODE=false`, `GEMINI\_API\_KEY` and `GEMINI\_MODEL`.

# Never commit this file.

# 

# \## Tests

# ```bat

# cd backend

# .venv\\Scripts\\python.exe -m pytest -q

# ```

# 

# \## Limitations

# \- No login: do not put it online or store real customer data.

# \- Email sending, Google Sheets and n8n are not connected.

# \- A public version for European users needs Gemini paid services.

# \- AI results can be wrong and should be checked by a person.

