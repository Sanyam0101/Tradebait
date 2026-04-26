# 🤖 TradeBait — Binance Futures Trading Bot

A lightweight, CLI-driven Python bot for placing orders on **Binance Futures** with built-in validation, structured logging, and clean architecture.

---

## ✨ Features

- 📈 Place **market** and **limit** orders on Binance Futures
- ✅ Input validation for side, order type, quantity, and price
- 🪵 Structured, rotating file logging
- 🔐 Secure credential management via `.env` (never committed)
- 🧪 Includes a test module for quick connection checks

---

## 🛠️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/Sanyam0101/Tradebait.git
cd Tradebait
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your API keys

Create a `.env` file in the `Trading bot/` directory:
```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

> ⚠️ **Never commit your `.env` file.** It is already included in `.gitignore`.

---

## 🚀 Usage

Run the bot from the project root:

```bash
# Market Order
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Limit Order
python -m bot.cli --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3000
```

### CLI Arguments

| Argument     | Required | Description                        |
|--------------|----------|------------------------------------|
| `--symbol`   | ✅       | Trading pair (e.g. `BTCUSDT`)      |
| `--side`     | ✅       | `BUY` or `SELL`                    |
| `--type`     | ✅       | `MARKET` or `LIMIT`                |
| `--quantity` | ✅       | Order quantity (float)             |
| `--price`    | ❌       | Required for `LIMIT` orders only   |

---

## 📁 Project Structure

```
Trading bot/
├── bot/
│   ├── __init__.py
│   ├── cli.py            # Argument parsing & entry point
│   ├── client.py         # Binance Futures client wrapper
│   ├── orders.py         # Order creation logic
│   ├── validators.py     # Input validation helpers
│   ├── logging_config.py # Logging setup
│   └── test.py           # Connection test
├── logs/                 # Auto-generated log files
├── requirements.txt
└── .env                  # ⚠️ NOT committed — create manually
```

---

## 📦 Dependencies

- [`python-binance`](https://python-binance.readthedocs.io/) — Binance API client
- [`python-dotenv`](https://pypi.org/project/python-dotenv/) — `.env` file loader

---

## ⚠️ Disclaimer

This bot is for **educational purposes only**. Trading cryptocurrencies involves significant risk. Use at your own risk. The authors are not responsible for any financial losses.

---

## 📄 License

MIT © 2024 TradeBait
