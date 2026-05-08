import os
import time

from dotenv import load_dotenv
from binance.client import Client

load_dotenv()


class BinanceFuturesClient:

    def __init__(self):

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise EnvironmentError(
                "Missing Binance API credentials in .env"
            )

        self.client = Client(
            api_key,
            api_secret,
            testnet=True,
        )

        # Futures Testnet Endpoint
        self.client.FUTURES_URL = (
            "https://testnet.binancefuture.com/fapi"
        )

        # Sync Binance server time
        server_time = self.client.futures_time()

        system_time = int(time.time() * 1000)

        self.client.timestamp_offset = (
            server_time["serverTime"] - system_time
        )

    def create_futures_order(self, **kwargs):

        return self.client.futures_create_order(
            **kwargs
        )