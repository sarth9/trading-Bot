"""Order placement logic."""

from __future__ import annotations

from typing import Any

from bot.client import TradingClient


class OrderService:
    """Service layer for creating futures orders."""

    def __init__(self, client: TradingClient) -> None:
        self.client = client

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict[str, Any]:
        """Create a market or limit order."""
        payload: dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            payload["price"] = price
            payload["timeInForce"] = "GTC"

        return self.client.create_order(**payload)