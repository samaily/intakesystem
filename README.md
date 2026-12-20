
# MyNextStepHealth | Patient Intake System

A web-based patient intake system. Patients complete a health intake form online, the submission is validated and stored securely, and staff are notified by email so they can review the request and follow up.

**Live demo:** [intakesystem.vercel.app](https://intakesystem.vercel.app/)

![Python](https://img.shields.io/badge/Python-Flask-3776AB?logo=python&logoColor=white)
![Frontend](https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JavaScript-E34F26)
![Deployed on Vercel](https://img.shields.io/badge/Deployed%20on-Vercel-000000?logo=vercel)
![CI](https://img.shields.io/badge/CI-Automated%20Tests-2088FF?logo=githubactions&logoColor=white)

## Overview

Paper and ad-hoc intake processes are slow and easy to lose track of. This project replaces them with a single guided form that collects the information staff need, stores it in one place, and alerts the team the moment a new request arrives.

## Key Features

- **Automated intake form:** a guided health intake form with client-side validation
- **Email notifications:** staff are emailed automatically whenever a form is submitted
- **Streamlined data collection:** patient information and requests are captured in a consistent structure
- **Server-side validation:** the backend checks every submission before it is stored
- **Secure storage:** submissions are saved in a database with restricted access
- **CI pipeline:** automated tests run on every change to check functionality and reliability

## How It Works

1. A patient opens the site and completes the intake form.
2. The frontend validates the input and sends it to the backend over HTTPS.
3. The Flask backend validates the data again, stores the submission, and triggers a notification.
4. Staff receive an email, review the submission, and follow up with the patient.

## Architecture

```mermaid
flowchart TD
    P["Patient<br/>completes the intake form"] -->|HTTPS| F["Frontend<br/>HTML / CSS / JavaScript<br/>form + validation"]
    F -->|API request| B["Backend<br/>Flask / Python<br/>validation + application logic"]
    B -->|store data| D[("Database<br/>patient records and submissions")]
    B -->|trigger notification| E["Email service<br/>Gmail / SMTP"]
    E -->|email notification| S["Admin / Staff<br/>review and follow up"]

    SEC["Security layer<br/>HTTPS, input validation, access control,<br/>secure environment variables,<br/>restricted access to patient records"]
    SEC -.protects.- B
    SEC -.protects.- D
```

| Layer | Technology | Responsibility |
|---|---|---|
| Frontend | HTML, CSS, JavaScript | Intake form, validation, submission interface |
| Backend | Python, Flask | Receives submissions, validates, processes data, controls database access |
| Database | Persistent storage | Patient records and intake submissions |
| Email | Gmail / SMTP | Notifies staff when a form is submitted |
| Hosting | Vercel | Serves the deployed application |

## Security

- HTTPS encryption for all traffic
- Input validation on both the client and the server
- Authentication and access control for staff-facing functionality
- Secrets kept in environment variables, never committed to the repository
- Restricted access to patient records

## Getting Started

> Adjust file names and commands below to match your repository.

### Prerequisites
- Python 3.10 or newer
- An email account (or SMTP provider) for sending notifications

### Installation

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root (and add it to `.gitignore`):

```env
SECRET_KEY=your-secret-key
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@example.com
SMTP_PASSWORD=your-app-password
NOTIFY_EMAIL=staff-inbox@example.com
DATABASE_URL=your-database-connection-string
```

For Gmail, use an [app password](https://support.google.com/accounts/answer/185833) instead of your account password.

### Run locally

```bash
flask run
```

Then open `http://127.0.0.1:5000`.

## Testing and CI

Automated tests check that the application behaves correctly and reliably, and a CI pipeline runs them on every push and pull request so problems are caught before they reach production.

```bash
pytest
```

## Deployment

The application is deployed on Vercel at [intakesystem.vercel.app](https://intakesystem.vercel.app/). Set the same environment variables from the Configuration section in your Vercel project settings.

## Privacy Notice

This is a portfolio and demonstration project. Do not submit real patient or personal health information to the demo site. Handling real patient data requires compliance with applicable regulations (such as HIPAA in the US), which this project does not claim to provide.

## Roadmap

- Staff dashboard for reviewing and tracking submissions
- Submission status tracking (new, reviewed, contacted)
- Confirmation email to the patient
- Export submissions to CSV

## License

MIT
