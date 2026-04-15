"""Input validation helpers."""

from __future__ import annotations

from bot.exceptions import ValidationError


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}
VALID_MODES = {"MOCK", "LIVE"}


def validate_symbol(symbol: str) -> str:
    """Validate trading symbol."""
    cleaned = symbol.strip().upper()
    if not cleaned:
        raise ValidationError("Symbol is required.")
    if not cleaned.endswith("USDT"):
        raise ValidationError("Only USDT-M symbols are allowed, e.g. BTCUSDT.")
    return cleaned


def validate_side(side: str) -> str:
    """Validate order side."""
    cleaned = side.strip().upper()
    if cleaned not in VALID_SIDES:
        raise ValidationError("Side must be BUY or SELL.")
    return cleaned


def validate_order_type(order_type: str) -> str:
    """Validate order type."""
    cleaned = order_type.strip().upper()
    if cleaned not in VALID_ORDER_TYPES:
        raise ValidationError("Order type must be MARKET or LIMIT.")
    return cleaned


def validate_mode(mode: str) -> str:
    """Validate execution mode."""
    cleaned = mode.strip().upper()
    if cleaned not in VALID_MODES:
        raise ValidationError("Mode must be MOCK or LIVE.")
    return cleaned


def validate_quantity(quantity: float) -> float:
    """Validate quantity."""
    if quantity is None:
        raise ValidationError("Quantity is required.")
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0.")
    return quantity


def validate_price(price: float | None, order_type: str) -> float | None:
    """Validate price based on order type."""
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValidationError("Price must be greater than 0.")
        return price
    return None