# Binance Futures Trading Bot

A Python-based trading bot for Binance Futures Testnet, featuring both a command-line interface (CLI) and a web-based user interface (UI) built with Streamlit. This project demonstrates clean architecture, modular design, and production-ready practices for automated trading.


## 🚀 Live Demo
Check out the live version of the project here:

👉 [Trading Bot](https://trading-bot-xqkgza9xr4qxmixgwfju56.streamlit.app/)

An AI-powered trading bot with an interactive dashboard for real-time insights and automated strategies.
## Features

- **Order Types**: Place MARKET (immediate execution) and LIMIT (specified price) orders
- **Trade Sides**: Support for BUY and SELL operations
- **CLI Interface**: Command-line execution for quick trades
- **Web UI**: User-friendly Streamlit interface for interactive trading
- **Input Validation**: Robust validation for symbols, quantities, and prices
- **Error Handling**: Comprehensive exception handling with user-friendly messages
- **Logging**: Detailed logging of API requests, responses, and errors to file
- **Security**: Environment-based configuration for API keys (no hardcoding)

## Project Structure

```
trading_bot/
├── src/
│   ├── cli/              # Command-line interface logic
│   ├── services/         # Business logic for trading operations
│   ├── api/              # Binance API client wrapper
│   ├── utils/            # Utilities (logging, validation, exceptions)
│   └── config/           # Configuration management
├── tests/                # Unit tests
├── docs/                 # Documentation
├── main.py               # CLI entry point
├── app.py                # Streamlit UI entry point
├── requirements.txt      # Python dependencies
└── .env.example          # Environment variables template
```

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Binance Futures Testnet account with API keys

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd trading_bot
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
1. Copy the example file:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env` and add your Binance Testnet API keys:
   ```
   BINANCE_API_KEY=your_actual_api_key
   BINANCE_SECRET_KEY=your_actual_secret_key
   ```

## How to Run

### CLI Mode
Run trades directly from the command line:
```bash
python main.py <action> <order_type> <symbol> <quantity> [--price <price>]
```

### Web UI Mode
Launch the interactive web interface:
```bash
streamlit run app.py
```
This opens a browser window at `http://localhost:8501` with the trading interface.

## Example Usage

### CLI Examples
```bash
# Market buy 0.001 BTC
python main.py buy market BTCUSDT 0.001

# Limit sell 0.001 BTC at $50000
python main.py sell limit BTCUSDT 0.001 --price 50000

# Market sell 0.01 ETH
python main.py sell market ETHUSDT 0.01
```

### UI Examples
1. Open the web UI with `streamlit run app.py`
2. Select "BUY" from the dropdown
3. Choose "MARKET" order type
4. Enter symbol: "BTCUSDT"
5. Enter quantity: 0.001
6. Click "Place Order"
7. View the order confirmation and details

## Logging

All activities are logged to `trading_bot.log` in the project root directory. The log includes:
- API requests and responses
- Order placements
- Errors and exceptions
- Timestamps for all events

Log level is set to INFO, capturing both successful operations and issues.

## Assumptions

- Users have a Binance Futures Testnet account and API keys
- Internet connection is stable for API calls
- Testnet environment (no real funds at risk)
- Basic familiarity with command-line tools

## Tech Stack

- **Language**: Python 3.8+
- **CLI Framework**: argparse (built-in)
- **Web UI**: Streamlit
- **API Client**: python-binance
- **Configuration**: python-dotenv
- **Logging**: Python logging module
- **Testing**: unittest (built-in)

## Future Improvements

- Add order cancellation and modification features
- Implement position tracking and portfolio management
- Integrate real-time price feeds and charts
- Add risk management (stop-loss, take-profit)
- Support for multiple exchanges
- Docker containerization for easy deployment
- REST API endpoints for external integrations
- Advanced order types (OCO, trailing stops)

---

**Disclaimer**: This is for educational and testing purposes only. Use at your own risk. Always test thoroughly before using with real funds.
