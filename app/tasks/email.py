from typing import Optional
from app.core.config import settings
from celery import shared_task

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


@shared_task
def send_verification_email(email: str, code: str):
    try:
        # Create the email message
        msg = MIMEMultipart()
        msg['From'] = settings.SMTP_USER
        msg['To'] = email
        msg['Subject'] = "Verify your email"
        body = f"Your code is <code>{code}</code>. verify your email"
        msg.attach(MIMEText(body, 'html'))
        # Setup the server
        server = smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT)
        server.starttls()  # Secure the connection
        server.login(settings.SMTP_USER, settings.SMTP_PASS)  # Login to Gmail
        # Send email
        text = msg.as_string()
        server.sendmail(settings.SMTP_USER, email, text)
        server.quit()
        print("Email sent successfully")
    except Exception as e:
        print(f"Failed to send email: {e}")
