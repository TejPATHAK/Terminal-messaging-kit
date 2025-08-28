#!/usr/bin/env python3
import argparse, os, sys
from dotenv import load_dotenv
import tweepy

load_dotenv()

API_KEY = os.getenv("TWITTER_API_KEY")
API_SECRET = os.getenv("TWITTER_API_SECRET")
ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
ACCESS_SECRET = os.getenv("TWITTER_ACCESS_SECRET")

def post_tweet(status: str):
    if not all([API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET]):
        raise SystemExit("Missing Twitter credentials in .env")
    auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
    api = tweepy.API(auth)
    api.update_status(status=status)
    print("✅ Tweet posted.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Post a tweet using Tweepy and env creds.")
    parser.add_argument("--status", required=True, help="Tweet text")
    args = parser.parse_args()
    post_tweet(args.status)
