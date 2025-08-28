#!/usr/bin/env bash
set -euo pipefail

if [[ ! -f ".env" ]]; then
  echo "Missing .env. Copy .env.example to .env and fill values." >&2
  exit 1
fi

# load .env
export $(grep -v '^#' .env | xargs -d '\n' -I {} echo {} | xargs)

: "${TWILIO_ACCOUNT_SID:?Missing TWILIO_ACCOUNT_SID}"
: "${TWILIO_AUTH_TOKEN:?Missing TWILIO_AUTH_TOKEN}"
: "${TWILIO_WHATSAPP_FROM:?Missing TWILIO_WHATSAPP_FROM}"
: "${TWILIO_WHATSAPP_TO:?Missing TWILIO_WHATSAPP_TO}"

BODY="${1:-Hello from Terminal WhatsApp!}"

curl -sS -X POST "https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Messages.json"   --data-urlencode "To=${TWILIO_WHATSAPP_TO}"   --data-urlencode "From=${TWILIO_WHATSAPP_FROM}"   --data-urlencode "Body=${BODY}"   -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}" | jq .
