# LeadPilot: Deployment Guide

**Demonstration project. Use fictional data only.**

## Current status

LeadPilot is ready to run on your own Windows PC. It is **not ready to be put on the internet**, because it has no login. Anyone with the address could read and change the leads.

## Run on a Windows PC (Command Prompt)

Install Python 3.12 or 3.13, Node.js 24 LTS and Git. Then:

```bat
git clone https://github.com/metz911/ai-lead-manager.git
cd ai-lead-manager\backend
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
.venv\Scripts\python.exe -m app.seed
.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open a second window in the `ai-lead-manager\frontend` folder:

```bat
npm install
node node_modules\vite\bin\vite.js
```

Open http://localhost:5173

The repository is private, so Git asks you to sign in to GitHub.

## Showing it to a client

Share your screen or send the demo video. Keep the `.env` file and API key hidden.

## Before putting it online

- [ ] Add a login and protect every API address
- [ ] Limit how often the enquiry form can be submitted
- [ ] Use HTTPS
- [ ] Use a host that keeps the database file after restarts, or move to a hosted database
- [ ] Use a production build (`npm run build`), not the development server
- [ ] Route `/api` requests to the backend (the Vite proxy only works in development)
- [ ] Run the backend without `--reload`
- [ ] Store the API key in the host's secret settings
- [ ] Use Gemini paid services for users in Europe
- [ ] Add a privacy notice and a way to delete customer data, and get advice on GDPR
