import argparse  #USE TO READ THE COMMAND LINE ARGUMENTS
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import validate_order_type,validate_price,validate_quantity,validate_side

#asking for user Inpur


def parse_args():  #COLLECT THE USER INPUT FROM THE TERMINAL

    parser = argparse.ArgumentParser( #CREATING OBJECT OF PARSER
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair e.g. BTCUSDT",
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL",
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT",
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity",
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Required for LIMIT orders",
    )

    return parser.parse_args()


def main():

    try:

        args = parse_args()

        side = validate_side(args.side)

        order_type = validate_order_type(args.type)

        quantity = validate_quantity(
            args.quantity
        )

        validate_price(
            args.price,
            order_type,
        )

        print("\n--- ORDER REQUEST SUMMARY ----")

        print(f"Symbol      : {args.symbol.upper()}")
        print(f"Side        : {side}")
        print(f"Type        : {order_type}")
        print(f"Quantity    : {quantity}")

        if order_type == "LIMIT":
            print(f"Price       : {args.price}")

        client = BinanceFuturesClient()

        order_manager = OrderManager(client)

        result = order_manager.place_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=args.price,
        )

        print("\n--- ORDER RESPONSE ---")

        if result["success"]:

            data = result["data"]

            print(
                f"Order ID     : {data.get('orderId')}"
            )

            print(
                f"Status       : {data.get('status')}"
            )

            print(
                f"Executed Qty : {data.get('executedQty')}"
            )

            print(
                f"Avg Price    : {data.get('avgPrice')}"
            )

            print(
                "\nSUCCESS: Order placed successfully"
            )

        else:

            print(
                f"FAILED: {result['error']}"
            )

    except Exception as e:

        print(f"ERROR: {e}")


if __name__ == "__main__":
    main()