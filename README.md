# Binance Futures Trading Bot

A Python-based CLI trading bot for Binance Futures Testnet supporting multiple order types with robust validation, logging, and error handling.

## Features

### Core Orders
- **Market Orders** - Instant execution at current market price
- **Limit Orders** - Execution at specified price level

### Advanced Orders  
- **OCO Orders** - One-Cancels-Other (Take Profit + Stop Loss)
- **TWAP Orders** - Time-Weighted Average Price execution

## Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account
- API credentials from Binance Testnet

## Installation & Setup

### 1. Clone Repository
```bash
git clone <your-repository-url>
cd powertrader_binance_bot

### 2. Create Virtual Environment
python -m venv venv 
venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Configure API Credentials
create .env file in project root:
 
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here

### 5. Get Binance Testnet Credentials

Visit testnet.binancefuture.com

Register/Login to testnet account

Go to API Management

Generate new API Key

Copy credentials to .env file

## Usage Commands

### 1. Market Orders
```bash
python -m src.main market BTCUSDT BUY 0.001
python -m src.main market ETHUSDT SELL 0.01

### 2. Limit Orders
```bash
python -m src.main limit BTCUSDT BUY 0.002 --price 50000
python -m src.main limit ETHUSDT SELL 0.02 --price 3500

### 3. OCO Orders (Take Profit + Stop Loss)
```bash 
python -m src.main oco BTCUSDT SELL 0.001 --price 52000 --stop-price 48000 --stop-limit-price 47900
python -m src.main oco ETHUSDT SELL 0.01 --price 3600 --stop-price 3400 --stop-limit-price 3390

### 4. TWAP Orders (Time-Weighted Execution)
```bash
python -m src.main twap BTCUSDT BUY 0.003 --intervals 3 --delay 10
python -m src.main twap ETHUSDT SELL 0.03 --intervals 5 --delay 15