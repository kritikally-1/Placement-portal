import smtplib
from email.mime.text import MIMEText

SMTP_HOST = "localhost"
SMTP_PORT = 1025
FROM_EMAIL = "admin@placementportal.com"

def send_email(to, subject, body):

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL
    msg["To"] = to

    server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
    server.send_message(msg)
    server.quit()