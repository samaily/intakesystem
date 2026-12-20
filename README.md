
# MyNextStepHealth

A patient intake and triage **prototype** built with Flask. Patients submit an online intake form, the request is validated and saved to SQLite, and the chosen clinic is notified by email.

[![CI](https://github.com/samaily/intakesystem/actions/workflows/ci.yml/badge.svg)](https://github.com/samaily/intakesystem/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?logo=vercel)

**[Live demo](https://intakesystem.vercel.app/)** | Prototype only. Do not enter real patient data.

## Why this project

Clinic intake often relies on phone calls and unstructured emails. This project explores how a small web app can collect requests in a consistent format, store them, and alert the right clinic. Urgency is self-reported by the patient, and the app makes no clinical decisions.

<!-- Add screenshots: ![Intake form](docs/intake-form.png) -->

## Features

- Online intake form with client-side checks and **server-side validation**
- Submissions stored in **SQLite**, with clinics managed in the database (seeded with Bowes Road Dental Practice and Medi Family Clinic)
- **Email notification** to the selected clinic via Gmail SMTP, with urgency in the subject line
- Clinic-specific intake links (https://intakesystem.vercel.app/intake)
- **CSRF protection** and **rate limiting** on form submissions
- Staff dashboard built but deliberately **disabled** (returns 403) until authentication exists
- **Docker** image and **GitHub Actions** pipeline (lint, tests, dependency audit)

## Tech stack

| Area | Tools |
|---|---|
| Backend | Python 3.12, Flask, SQLite |
| Frontend | Jinja templates, HTML, CSS, vanilla JavaScript |
| Security | Flask-WTF (CSRF), Flask-Limiter, parameterised SQL |
| Quality | Pytest, Ruff, pip-audit |
| DevOps | Docker, GitHub Actions, Vercel |

## Architecture

```mermaid
flowchart LR
    P["Patient"] --> S["CSRF + rate limiting"]
    subgraph Flask app
        S --> R["Routes + validation"]
    end
    R -->|parameterised SQL| DB[("SQLite")]
    R -->|SMTP / STARTTLS| E["Gmail"] --> C["Clinic inbox"]
```

## Security

| Measure | Purpose |
|---|---|
| CSRF tokens (Flask-WTF) | Stops other sites from submitting forms on a visitor's behalf |
| Rate limiting (5 per hour on `/intake`) | Reduces spam and abuse of the email quota |
| Server-side validation | Browser checks can be bypassed, so the server re-checks every field and the selected clinic |
| Parameterised queries | Prevents SQL injection |
| Disabled dashboard routes | Patient records are not viewable through the web interface |
| Secrets in environment variables | Credentials stay out of the repository; `.env` and `*.db` are git- and docker-ignored |
| `pip-audit` in CI | Fails the build if a dependency has a known vulnerability |

These controls reduce common risks but do not make the app suitable for real patient data.

## Quick start

```bash
git clone https://github.com/samaily/intakesystem.git
cd intakesystem
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                                        # http://127.0.0.1:5000
```

**Environment variables** (set in your shell or in `~/.env`; without them the app still runs but cannot send email):

| Variable | Purpose |
|---|---|
| `MNSH_EMAIL` | Gmail address used to send notifications |
| `MNSH_PASSWORD` | Gmail app password |
| `MNSH_SECRET` | Random string for signing session cookies |

**Docker**

```bash
docker build -t mynextstephealth .
docker run --rm -p 5000:5000 --env-file .env mynextstephealth
```

## Tests and CI

```bash
pip install -r requirements-dev.txt
python -m pytest -v && python -m ruff check . && python -m pip_audit
```

GitHub Actions runs these checks on every push and pull request to `main`.

## Limitations and next steps

- No user authentication yet; the status-update route needs protecting before the dashboard is re-enabled
- Contact form is missing its CSRF token field and currently rejects submissions
- Notification emails should HTML-escape submitted values
- The Vercel demo stores data in `/tmp`, so it is temporary; a hosted version needs PostgreSQL
- Test coverage is small (4 route tests); form submission, validation and email sending need tests

## Disclaimer

An educational prototype. It is not a medical device or clinical triage tool and is not compliant with health-data regulations. In an emergency, contact your local emergency services.
