"""Custom exception classes for the trading bot."""


class TradingBotError(Exception):
    """Base exception for trading bot errors."""


class ValidationError(TradingBotError):
    """Raised when CLI input validation fails."""


class BinanceClientError(TradingBotError):
    """Raised when Binance client operations fail."""