"""CLI entry point for the trading bot."""

from __future__ import annotations

import argparse
from typing import Any

from bot.client import get_trading_client
from bot.exceptions import BinanceClientError, ValidationError
from bot.logging_config import setup_logging
from bot.orders import OrderService
from bot.validators import (
    validate_mode,
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


def build_parser() -> argparse.ArgumentParser:
    """Build command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Place MARKET or LIMIT orders on Binance Futures Testnet."
    )
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--order-type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price, required for LIMIT")
    parser.add_argument(
        "--mode",
        default="MOCK",
        help="Execution mode: MOCK or LIVE (default: MOCK)",
    )
    return parser


def format_avg_price(response: dict[str, Any]) -> str:
    """Extract average price if present."""
    avg_price = response.get("avgPrice")
    if avg_price is None:
        return "N/A"
    return str(avg_price)


def run() -> int:
    """Execute the CLI workflow."""
    logger = setup_logging()
    parser = build_parser()
    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        mode = validate_mode(args.mode)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        logger.info(
            "Validated CLI input | mode=%s symbol=%s side=%s order_type=%s quantity=%s price=%s",
            mode,
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        client = get_trading_client(mode=mode, logger=logger)
        service = OrderService(client=client)

        print("\n=== ORDER REQUEST SUMMARY ===")
        print(f"Mode       : {mode}")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Order Type : {order_type}")
        print(f"Quantity   : {quantity}")
        print(f"Price      : {price if price is not None else 'N/A'}")

        response = service.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print("\n=== ORDER RESPONSE ===")
        print(f"Order ID     : {response.get('orderId', 'N/A')}")
        print(f"Status       : {response.get('status', 'N/A')}")
        print(f"Executed Qty : {response.get('executedQty', 'N/A')}")
        print(f"Avg Price    : {format_avg_price(response)}")
        print(f"Mock Mode    : {response.get('mockMode', False)}")
        print("\nSUCCESS: Order processed successfully.")

        logger.info("Order processed successfully with orderId=%s", response.get("orderId"))
        return 0

    except ValidationError as exc:
        logger.error("Validation error: %s", exc)
        print(f"\nFAILED: Validation error -> {exc}")
        return 1
    except BinanceClientError as exc:
        logger.error("Binance client error: %s", exc)
        print(f"\nFAILED: Binance error -> {exc}")
        return 1
    except Exception as exc:
        logger.exception("Unhandled application error.")
        print(f"\nFAILED: Unexpected error -> {exc}")
        return 1