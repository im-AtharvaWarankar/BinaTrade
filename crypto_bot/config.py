import os

API_KEY = os.getenv('BINANCE_API_KEY', 'your_testnet_api_key_here')
API_SECRET = os.getenv('BINANCE_API_SECRET', 'your_testnet_api_secret_here')

TESTNET_FUTURES_BASE_URL = 'https://testnet.binancefuture.com'

RECV_WINDOW = 5000
DEFAULT_SYMBOL = 'BTCUSDT'
DEFAULT_QUANTITY = 0.001

MAX_RETRIES = 3
RETRY_BACKOFF = 1.5

LOG_FILE = 'logs/bot_logs.txt'
