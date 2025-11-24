"""client.py
Simple Binance Futures client wrapper. Uses python-binance.
Configure API keys in a .env file or environment variables:
  API_KEY, API_SECRET
"""
import os
from dotenv import load_dotenv
try:
    from binance.client import Client
except Exception:
    # If python-binance isn't installed, we still provide a mock-like fallback for dry-run/testing.
    Client = None

load_dotenv()

API_KEY = os.getenv('API_KEY')
API_SECRET = os.getenv('API_SECRET')

def get_client():
    if Client is None:
        raise RuntimeError('python-binance not installed. Run: pip install python-binance')
    return Client(api_key=API_KEY, api_secret=API_SECRET)
