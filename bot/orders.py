from binance.exceptions import BinanceAPIException

from bot.logging_config import setup_logger

logger = setup_logger()


class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
    ):

        try:

            payload = {
                "symbol": symbol.upper(),
                "side": side,
                "type": order_type,
                "quantity": quantity,
            }

            if order_type == "LIMIT":
                payload["price"] = price
                payload["timeInForce"] = "GTC"

            logger.info(f"Order Request: {payload}")

            response = self.client.create_futures_order(
                **payload
            )

            logger.info(f"Order Response: {response}")

            return {
                "success": True,
                "data": response,
            }

        except BinanceAPIException as e:

            logger.error(
                f"Binance API Error: {e.message}"
            )

            return {
                "success": False,
                "error": e.message,
            }

        except Exception as e:

            logger.exception("Unexpected Error")

            return {
                "success": False,
                "error": str(e),
            }