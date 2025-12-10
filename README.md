# Ragul's Binance Futures Bot (starter)
This is a starter implementation for the **Binance Futures Order Bot** assignment.
The project skeleton implements market and limit order CLIs, example advanced strategies (OCO, TWAP),
input validation and structured logging.

## Project structure
```
/mnt/data/kabi_binance_bot/
├── src/
│   ├── client.py
│   ├── market_orders.py
│   ├── limit_orders.py
│   └── advanced/
│       ├── oco.py
│       └── twap.py
├── bot.log
├── .env.example
├── report.pdf
└── README.md
```

## Quick setup
1. Create a virtualenv and install deps:
   ```
   python -m venv venv
   source venv/bin/activate
   pip install python-binance python-dotenv
   ```
2. Copy `.env.example` to `.env` and add your API keys.

3. Run a market order example:
   ```
   python src/market_orders.py BTCUSDT BUY 0.001
   ```

## Important notes
- The original assignment PDF was provided alongside this project; refer to it for exact grading rules:
  file:///mnt/data/cdeeeaa3-8c3b-4835-baec-62d02e979a45.pdf
- This starter is intended for educational/demo use. Trading with real funds requires exhaustive testing on testnet.

## What I implemented
- Input validation
- Structured logging to `bot.log`
- Example advanced strategies (OCO simplified, TWAP)
- Clear file / module separation to meet submission rules
