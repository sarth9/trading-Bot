"""Binance Futures client implementations for LIVE and MOCK modes."""

from __future__ import annotations

import logging
import os
import time
from typing import Any, Protocol

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

from bot.exceptions import BinanceClientError

load_dotenv()


class TradingClient(Protocol):
    """Protocol for trading clients."""

    def create_order(self, **kwargs: Any) -> dict[str, Any]:
        """Create an order."""


class BinanceFuturesClient:
    """Thin wrapper around python-binance for Binance Futures Testnet."""

    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise BinanceClientError(
                "Missing BINANCE_API_KEY or BINANCE_API_SECRET in environment."
            )

        try:
            self.client = Client(api_key=api_key, api_secret=api_secret)
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
            self.logger.info("Initialized Binance Futures Testnet client successfully.")
        except Exception as exc:
            self.logger.exception("Failed to initialize Binance client.")
            raise BinanceClientError(f"Failed to initialize Binance client: {exc}") from exc

    def create_order(self, **kwargs: Any) -> dict[str, Any]:
        """Create a futures order on testnet."""
        self.logger.info("Sending LIVE order request to Binance: %s", kwargs)
        try:
            response = self.client.futures_create_order(**kwargs)
            self.logger.info("Received LIVE Binance order response: %s", response)
            return response
        except (BinanceAPIException, BinanceRequestException) as exc:
            self.logger.exception("Binance API/request error during LIVE order creation.")
            raise BinanceClientError(f"Binance order failed: {exc}") from exc
        except Exception as exc:
            self.logger.exception("Unexpected error during LIVE order creation.")
            raise BinanceClientError(f"Unexpected Binance error: {exc}") from exc


class MockBinanceFuturesClient:
    """Mock client that simulates Binance order responses locally."""

    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger
        self.logger.info("Initialized MOCK Binance Futures client successfully.")

    def create_order(self, **kwargs: Any) -> dict[str, Any]:
        """Simulate a futures order response."""
        self.logger.info("Sending MOCK order request: %s", kwargs)

        symbol = kwargs["symbol"]
        side = kwargs["side"]
        order_type = kwargs["type"]
        quantity = kwargs["quantity"]
        price = kwargs.get("price")

        timestamp_ms = int(time.time() * 1000)
        order_id = timestamp_ms

        if order_type == "MARKET":
            response = {
                "orderId": order_id,
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "status": "FILLED",
                "executedQty": str(quantity),
                "avgPrice": "65000.12",
                "price": "0",
                "timeInForce": "GTC",
                "transactTime": timestamp_ms,
                "mockMode": True,
            }
        else:
            response = {
                "orderId": order_id,
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "status": "NEW",
                "executedQty": "0",
                "avgPrice": "0.00",
                "price": str(price),
                "timeInForce": "GTC",
                "transactTime": timestamp_ms,
                "mockMode": True,
            }

        self.logger.info("Received MOCK order response: %s", response)
        return response


def get_trading_client(mode: str, logger: logging.Logger) -> TradingClient:
    """Return the appropriate client for the requested mode."""
    if mode == "LIVE":
        return BinanceFuturesClient(logger=logger)
    return MockBinanceFuturesClient(logger=logger)