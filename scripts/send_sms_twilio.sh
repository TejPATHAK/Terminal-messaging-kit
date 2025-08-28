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
: "${TWILIO_SMS_FROM:?Missing TWILIO_SMS_FROM}"
: "${TWILIO_SMS_TO:?Missing TWILIO_SMS_TO}"

BODY="${1:-Hello from Terminal SMS!}"

curl -sS -X POST "https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Messages.json"   --data-urlencode "To=${TWILIO_SMS_TO}"   --data-urlencode "From=${TWILIO_SMS_FROM}"   --data-urlencode "Body=${BODY}"   -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}" | jq .
