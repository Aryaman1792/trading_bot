# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

This project was built as part of a technical assessment and demonstrates:

- Clean architecture
- Input validation
- Proper error handling
- Structured logging
- Separation of concerns

---

## 🚀 Features

- ✅ Market Orders  
- ✅ Limit Orders  
- ✅ BUY and SELL support  
- ✅ CLI-based interface  
- ✅ Structured codebase  
- ✅ Logging to file  
- ✅ Exception handling  
- ✅ Input validation  

---

## 🏗 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py          # Binance client wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging configuration
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🛠 Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/Aryaman1792/trading_bot.git
cd trading_bot
```

### 2️⃣ Create Virtual Environment

**Mac/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure API Credentials

Create a `.env` file in the project root.

Copy content from `.env.example` and add your Binance Futures Testnet credentials:

```
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret_key
```

Testnet Base URL used:

```
https://testnet.binancefuture.com
```

---

## ▶ Usage Examples

### 📌 MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Example Output:

```
===== ORDER REQUEST =====
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001
=========================

===== ORDER RESPONSE =====
Order ID: 123456789
Status: FILLED
Executed Qty: 0.001
Avg Price: 59234.10
==========================

✅ Order placed successfully!
```

---

### 📌 LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

---

## 📝 Logging

All API requests, responses, and errors are logged to:

```
logs/trading_bot.log
```

Logging includes:

- Order request parameters  
- Binance API responses  
- Validation errors  
- Network/API exceptions  

---

## ⚠ Assumptions

- User has an active Binance Futures Testnet account  
- Sufficient USDT balance exists on Testnet  
- Only USDT-M Futures are supported  
- MARKET and LIMIT orders are implemented  

---

## 🧠 Design Decisions

### Separation of Layers

- **CLI Layer** (`cli.py`)
- **Client Layer** (`client.py`)
- **Business Logic Layer** (`orders.py`)
- **Validation Layer** (`validators.py`)
- **Logging Configuration**

### Additional Decisions

- Used `python-binance` for clean integration  
- All user inputs validated before API call  
- Errors handled gracefully with clear CLI feedback  

---

## ✅ Acceptance Criteria Coverage

| Requirement | Status |
|-------------|--------|
| Place MARKET orders | ✔ |
| Place LIMIT orders | ✔ |
| BUY & SELL support | ✔ |
| CLI validation | ✔ |
| Logging | ✔ |
| Error handling | ✔ |
| Structured architecture | ✔ |
| README & instructions | ✔ |

---

## 👨‍💻 Author

**Aryaman Chaliha**
