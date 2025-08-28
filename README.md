
# Terminal Messaging Kit 🚀

Send **Email**, **WhatsApp**, **Tweet**, and **SMS** directly from the Linux terminal using simple commands.
This project uses portable CLI-friendly approaches with Python and `curl` for API calls.

## 📦 Contents
- `scripts/send_email.py` — Send email via SMTP (Gmail/Outlook or any SMTP)
- `scripts/send_sms_twilio.sh` — Send SMS via Twilio REST API (using `curl`)
- `scripts/send_whatsapp_twilio.sh` — Send WhatsApp via Twilio Sandbox (using `curl`)
- `scripts/send_tweet.py` — Post a tweet via Twitter/X API (Tweepy)
- `menu.py` — One menu to send Email / WhatsApp / Tweet / SMS interactively
- `.env.example` — Copy to `.env` and fill your credentials
- `requirements.txt` — Python dependencies

> ⚠️ Note: WhatsApp official API requires a Business/Sandbox setup (Twilio WhatsApp Sandbox is quick to test). SMS also needs a Twilio number.
> For Gmail SMTP, create an App Password and enable "2-Step Verification".

---

## 🔧 Quick Start

```bash
# 1) Unzip and enter folder
unzip terminal-messaging-kit.zip
cd terminal-messaging-kit

# 2) Create and edit your environment
cp .env.example .env
# (open .env and fill values)

# 3) Create a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate

# 4) Install Python deps
pip install -r requirements.txt

# 5) Try the menu!
python menu.py
```

---

## 🔑 Environment Variables

Copy `.env.example` to `.env` and set:

```ini
# --- EMAIL (SMTP) ---
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_FROM=Your Name <your_email@gmail.com>
EMAIL_TO=recipient@example.com

# --- TWILIO (SMS) ---
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_SMS_FROM=+1234567890           # Twilio phone number (SMS-capable)
TWILIO_SMS_TO=+919876543210           # Destination number with country code

# --- TWILIO (WhatsApp) ---
# After joining Twilio WhatsApp Sandbox, you usually send from whatsapp:+14155238886
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
TWILIO_WHATSAPP_TO=whatsapp:+919876543210

# --- TWITTER / X ---
TWITTER_API_KEY=
TWITTER_API_SECRET=
TWITTER_ACCESS_TOKEN=
TWITTER_ACCESS_SECRET=
```

---

## ▶️ Individual Commands

### Email
```bash
source .venv/bin/activate
python scripts/send_email.py --subject "Hello from CLI" --body "This is a test email."
```

### SMS (Twilio via curl)
```bash
bash scripts/send_sms_twilio.sh "Hello from Linux Terminal SMS!"
```

### WhatsApp (Twilio via curl)
```bash
bash scripts/send_whatsapp_twilio.sh "Hello from Linux Terminal WhatsApp!"
```

### Tweet
```bash
source .venv/bin/activate
python scripts/send_tweet.py --status "Hello Twitter, from Linux terminal! #CLI #Linux"
```

---

## 🧪 Notes & Tips
- **WhatsApp via pywhatkit** is possible but requires WhatsApp Web and a graphical browser session; this kit uses the official Twilio Sandbox route for reliability from pure CLI/servers.
- **SMS** requires a Twilio number enabled for SMS.
- **Twitter/X** requires a developer account and keys with write permission.
- Keep your `.env` safe and never commit secrets to GitHub.

---

## 🛡️ Security Best Practices
- Use **App Passwords** (Gmail) or limited-scope **tokens**.
- Store secrets in `.env` (never in code).
- Rotate keys regularly.
- Prefer environment variables on servers (e.g., systemd `EnvironmentFile=`).

---

## 📄 License
MIT
