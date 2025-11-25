# Registration Web App (Flask + Firestore Emulator + Celery)

A simple registration web application built entirely in **Python**.  
Users can register via a plain HTML form. On registration:

- User data is saved in **Firestore** (emulator).
- A **background Celery worker** sends a welcome email asynchronously using SMTP (MailHog).

This project demonstrates:
- Local development with Firebase Firestore emulator
- Async background jobs in Python
- Unit testability with Pytest
- Documentation for review
- GitHub‑ready structure

---

##  Tech Stack

- **Frontend:** Plain HTML form served by Flask
- **Backend:** Flask (Python)
- **Database:** Firestore Emulator (via `google-cloud-firestore`)
- **Async jobs:** Celery + Redis
- **Email:** smtplib + MailHog (SMTP emulator)
- **Testing:** Pytest

---


### Prerequisites
- Python 3.10+
- pip install -r requirements.txt
- Firebase CLI: `npm install -g firebase-tools`
- Redis (for Celery broker):
  ```bash
  docker run -d -p 6379:6379 redis

