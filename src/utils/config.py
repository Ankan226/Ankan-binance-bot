import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_SECRET_KEY')

    if not api_key or not api_secret:
        raise ValueError("Missing keys! Check .env file.")

    # FIX: We use 'testnet=True' to automatically set the correct URLs
    client = Client(api_key, api_secret, testnet=True)
    return client