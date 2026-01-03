import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Telegram Bot Token from @BotFather
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN environment variable is required. Please set it in your .env file.")

# Email for all redemptions (required)
HARDCODED_EMAIL = os.getenv('HARDCODED_EMAIL')
if not HARDCODED_EMAIL:
    raise ValueError("HARDCODED_EMAIL environment variable is required. Please set it in your .env file.")

# OnlyHub API Configuration (Main API)
ONLYHUB_API_URL = 'https://onlyhub.top/send_email'
ONLYHUB_STATUS_URL = 'https://onlyhub.top/red_status'

# OnlyHub API Headers (for all requests)
ONLYHUB_HEADERS = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'origin': 'https://onlyhub.top',
    'priority': 'u=1, i',
    'referer': 'https://onlyhub.top/RedeemPage',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'cookie': 'ext_name=ojplmecpdpgccookcobabopnaifgidhf'
}

# Headers specifically for sending emails (includes content-type)
ONLYHUB_EMAIL_HEADERS = {
    **ONLYHUB_HEADERS,
    'content-type': 'application/json'
}

# Bot Configuration
CHECK_INTERVAL = 5  # seconds between status checks
MAX_RETRIES = 10  # maximum number of status checks before giving up
