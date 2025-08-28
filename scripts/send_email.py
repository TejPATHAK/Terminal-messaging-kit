#!/usr/bin/env python3
import smtplib, argparse, os, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT   = int(os.getenv("EMAIL_SMTP_PORT", "587"))
USERNAME    = os.getenv("EMAIL_USERNAME")
PASSWORD    = os.getenv("EMAIL_PASSWORD")
FROM        = os.getenv("EMAIL_FROM", USERNAME or "")
TO_DEFAULT  = os.getenv("EMAIL_TO", "")

def send_email(subject: str, body: str, to: str = None):
    if not USERNAME or not PASSWORD:
        raise SystemExit("Missing EMAIL_USERNAME or EMAIL_PASSWORD in .env")
    to = to or TO_DEFAULT
    if not to:
        raise SystemExit("Missing recipient. Provide --to or set EMAIL_TO in .env")

    msg = MIMEMultipart()
    msg["From"] = FROM or USERNAME
    msg["To"] = to
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    context = ssl.create_default_context()
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls(context=context)
        server.login(USERNAME, PASSWORD)
        server.sendmail(msg["From"], [to], msg.as_string())
    print("✅ Email sent to", to)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Send an email via SMTP using env vars")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--body", required=True, help="Email body (plain text)")
    parser.add_argument("--to", help="Recipient email (overrides EMAIL_TO)")
    args = parser.parse_args()
    send_email(args.subject, args.body, args.to)
