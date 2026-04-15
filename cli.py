import argparse
import logging

from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Simple Binance Futures Testnet Bot")

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        
        validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\n📌 Order Request:")
        print(vars(args))

        # connect to binance
        client = get_client()

        
        order = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

         
        print("\n✅ Order Successful")
        print({
            "orderId": order.get("orderId"),
            "status": order.get("status"),
            "executedQty": order.get("executedQty"),
            "avgPrice": order.get("avgPrice")
        })

    except Exception as e:
        logging.error(str(e))
        print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()