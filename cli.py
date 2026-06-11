import argparse
import os

from dotenv import load_dotenv

from bot.client import BinanceTestnetClient
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

load_dotenv()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

try:

    side = validate_side(args.side)

    order_type = validate_order_type(
        args.type
    )

    quantity = validate_quantity(
        args.quantity
    )

    if order_type == "LIMIT" and not args.price:
        raise ValueError(
            "Price required for LIMIT order"
        )

    client = BinanceTestnetClient(
        os.getenv("API_KEY"),
        os.getenv("API_SECRET")
    ).get_client()

    response = place_order(
        client,
        args.symbol,
        side,
        order_type,
        quantity,
        args.price
    )

    print("\nORDER SUMMARY")
    print("----------------")
    print("Order ID:", response.get("orderId"))
    print("Status:", response.get("status"))
    print("Executed Qty:",
          response.get("executedQty"))

    print("\nSUCCESS")

except Exception as e:

    print("FAILED:", str(e))