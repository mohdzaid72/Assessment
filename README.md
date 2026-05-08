# Binance Futures Testnet Trading Bot

A simple Python CLI application to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

---

## Features

- MARKET orders
- LIMIT orders
- BUY and SELL support
- CLI input validation
- Logging to file
- Exception handling
- Reusable modular structure

---

## Setup

### Clone Repository

```bash
git clone <repo_url>
cd trading_bot
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

---

### Install Requirements

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create `.env`

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

---

## Binance Futures Testnet

Register:

https://testnet.binancefuture.com

Generate Futures Testnet API credentials.

---

## Usage Examples

### MARKET BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### MARKET SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

### LIMIT BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

---

## Logs

Log file:

```text
logs/trading_bot.log
```

Logs include:

- API requests
- API responses
- Errors and exceptions

---

## Assumptions

- Binance USDT-M Futures Testnet
- User already has API credentials
- LIMIT orders use GTC
