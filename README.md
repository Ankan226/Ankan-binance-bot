# Binance Futures Trading Bot

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Create `.env` file with `BINANCE_API_KEY` and `BINANCE_SECRET_KEY`.

## Usage
**Market Order:**
`python src/market_orders.py BTCUSDT BUY 0.001`

**TWAP Strategy (Bonus):**
`python src/advanced/twap.py --symbol BTCUSDT --side BUY --qty 0.1 --duration 10 --chunks 5`

## Features
- Market & Limit Orders
- TWAP Algorithmic Execution
- Structured Logging to `bot.log`