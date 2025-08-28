#!/usr/bin/env python3
import os, subprocess, sys, argparse
from pathlib import Path

def ensure_env():
    if not Path(".env").exists():
        print("Missing .env. Copy .env.example to .env and fill values.")
        sys.exit(1)

def venv_python():
    # Use current Python; assume deps installed in venv by user
    return sys.executable

def main():
    parser = argparse.ArgumentParser(description="Terminal Messaging Kit Menu")
    parser.add_argument("--noninteractive", action="store_true", help="Use flags instead of prompt")
    parser.add_argument("--channel", choices=["email","sms","whatsapp","tweet"])
    parser.add_argument("--message", help="Message/body/status for SMS/WhatsApp/Tweet")
    parser.add_argument("--subject", help="Email subject")
    parser.add_argument("--to", help="Email recipient (overrides EMAIL_TO)")
    args = parser.parse_args()

    ensure_env()

    if args.noninteractive:
        if args.channel == "email":
            if not args.subject or not args.message:
                print("--subject and --message required for email in noninteractive mode")
                sys.exit(2)
            subprocess.check_call([venv_python(), "scripts/send_email.py", "--subject", args.subject, "--body", args.message] + (["--to", args.to] if args.to else []))
        elif args.channel == "sms":
            subprocess.check_call(["bash", "scripts/send_sms_twilio.sh", args.message or "Hello from CLI SMS!"])
        elif args.channel == "whatsapp":
            subprocess.check_call(["bash", "scripts/send_whatsapp_twilio.sh", args.message or "Hello from CLI WhatsApp!"])
        elif args.channel == "tweet":
            if not args.message:
                print("--message required for tweet in noninteractive mode")
                sys.exit(2)
            subprocess.check_call([venv_python(), "scripts/send_tweet.py", "--status", args.message])
        else:
            print("Specify --channel")
            sys.exit(2)
        return

    # Interactive menu
    while True:
        print("""
=== Terminal Messaging Kit ===
1) Send Email
2) Send SMS (Twilio)
3) Send WhatsApp (Twilio Sandbox)
4) Send Tweet (Twitter/X)
5) Quit
""".strip())
        choice = input("Choose an option [1-5]: ").strip()
        if choice == "1":
            subject = input("Subject: ").strip()
            body = input("Body: ").strip()
            to = input("Recipient email (blank to use EMAIL_TO): ").strip()
            cmd = [venv_python(), "scripts/send_email.py", "--subject", subject, "--body", body]
            if to:
                cmd += ["--to", to]
            subprocess.call(cmd)
        elif choice == "2":
            msg = input("SMS message: ").strip() or "Hello from CLI SMS!"
            subprocess.call(["bash", "scripts/send_sms_twilio.sh", msg])
        elif choice == "3":
            msg = input("WhatsApp message: ").strip() or "Hello from CLI WhatsApp!"
            subprocess.call(["bash", "scripts/send_whatsapp_twilio.sh", msg])
        elif choice == "4":
            status = input("Tweet text: ").strip()
            if status:
                subprocess.call([venv_python(), "scripts/send_tweet.py", "--status", status])
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
            
if __name__ == "__main__":
    main()
