import os
from celery import Celery
import smtplib
from email.mime.text import MIMEText

celery = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0"),
)

@celery.task
def send_welcome_email(email, full_name):
    msg = MIMEText(f"Hi {full_name}, thanks for registering!")
    msg["Subject"] = "Welcome!"
    msg["From"] = os.getenv("EMAIL_FROM", "no-reply@local.dev")
    msg["To"] = email

    smtp_host = os.getenv("SMTP_HOST", "localhost")
    smtp_port = int(os.getenv("SMTP_PORT", "1025"))

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.send_message(msg)
    print(f"Email sent to {email}")
