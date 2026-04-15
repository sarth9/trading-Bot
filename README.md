# Binance Futures Testnet Trading Bot

A small Python CLI application that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL
- CLI input validation
- Structured architecture
- Logging to file
- Error handling for validation, API, and network failures

## Project Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── cli.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── exceptions.py
│   └── logging_config.py
├── logs/
├── .env.example
├── README.md
├── requirements.txt
└── run.py