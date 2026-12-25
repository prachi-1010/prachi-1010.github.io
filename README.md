# Prachi Tataria — Portfolio Website

Live at **https://prachi-1010.github.io/** (built from **Flask**, **HTML**, **CSS**, and **JavaScript**, automatically frozen and deployed via GitHub Actions).

## Run Locally

```powershell
.\.venv\Scripts\python.exe app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Key Routes

- `/` — Main portfolio page (Hero, Research, Projects, Experience & Education, Community & Leadership, Skills, Contact)
- `/projects` & `/projects/<slug>` — Project archive and detailed architecture breakdowns
- `/links` — Quick links card (LinkedIn, Resume PDF, Email, Phone)
- `/contact` — Contact page (`POST /api/contact`)
- `/resume` — Serves `static/files/Prachi_Tataria_Resume.pdf`
- `/linkedin` — Redirects to `https://www.linkedin.com/in/prachi-tataria-890a2b28a/`
