# utils.py
import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_client(testnet: bool = True):
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')

    if not api_key or not api_secret:
        raise EnvironmentError('Set BINANCE_API_KEY and BINANCE_API_SECRET')

    # Create Binance client
    client = Client(api_key, api_secret)

    # Switch to Futures Testnet if enabled
    if testnet:
        client.API_URL = 'https://testnet.binancefuture.com'

    return client
