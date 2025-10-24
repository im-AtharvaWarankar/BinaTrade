# Binance Futures Trading Bot

Trading bot for Binance USDT-M Futures Testnet implemented in Python that supports various order types such as market, limit, and sophisticated strategies like Stop-Limit, OCO, TWAP, and Grid trading.

## Features

### Core Order Types
- Market Orders: Place immediate buy/sell at the present market price
- Limit Orders: Place orders at a specific price level

### Advanced Order Types
- Stop-Limit Orders: Activate limit orders when stop price is hit
- OCO (One-Cancels-the-Other): Place take-profit and stop-loss orders at the same time
- TWAP (Time-Weighted Average Price): Divide large orders into smaller portions over time
- Grid Trading: Unattended buy-low/sell-high trading within a price range

### Additional Features
- Input validation on all order parameters
- Robust error handling with retry logic
- Formatted logging to file with timestamps
- Dry-run mode for testing safely
- Interactive CLI interface
- Testnet integration for risk-free testing

## Requirements

- Python 3.8 or later
- Binance Futures Testnet account
- API credentials from Binance Testnet

## Installation

1. Clone or download this repository

2. Install required dependencies:
```
pip install -r crypto_bot/requirements.txt
```

3. Configure API credentials:

Set environment variables (recommended):
```
set BINANCE_API_KEY=your_testnet_api_key
set BINANCE_API_SECRET=your_testnet_api_secret
```

Or edit `crypto_bot/config.py` directly (not recommended for production).

## Getting Started

### Run Test Suite

Verify installation and test core functionality:
```
python -m crypto_bot.test_bot
```

This will run automated tests for market orders, limit orders, and input validation.

## Usage

### Basic Order Types

**Market Order**
```
python src/market_orders.py SYMBOL SIDE QUANTITY [--live]
```
Example:
```
python src/market_orders.py BTCUSDT BUY 0.01
```

**Limit Order**
```
python src/limit_orders.py SYMBOL SIDE QUANTITY PRICE [--live]
```
Example:
```
python src/limit_orders.py ETHUSDT SELL 0.05 2100
```

### Advanced Order Types

**Stop-Limit Order**
```bash
python src/advanced/stop_limit.py SYMBOL SIDE QUANTITY STOP_PRICE LIMIT_PRICE [--live]
```
Example:
```bash
python src/advanced/stop_limit.py BTCUSDT BUY 0.01 49000 49500
```
When market price reaches 49000 (stop price), a limit buy order is triggered at 49500.

**OCO Order**
```bash
python src/advanced/oco.py SYMBOL SIDE QUANTITY TP_PRICE SL_STOP SL_LIMIT [--live]
```
Example:
```bash
python src/advanced/oco.py BTCUSDT SELL 0.01 52000 48000 47500
```
Places both take-profit at 52000 and stop-loss at 48000/47500. When one is executed, the other is cancelled.

**TWAP Strategy**
```bash
python src/advanced/twap.py SYMBOL SIDE TOTAL_QUANTITY NUM_ORDERS INTERVAL_SECONDS [--live]
```
Example:
```bash
python src/advanced/twap.py BTCUSDT BUY 1.0 10 60
```
Splits 1.0 BTC into 10 orders every 60 seconds to reduce market impact.

**Grid Trading**
```bash
python src/advanced/grid.py SYMBOL LOWER_PRICE UPPER_PRICE NUM_GRIDS QUANTITY_PER_GRID [--live]
```
Example:
```bash
python src/advanced/grid.py BTCUSDT 45000 55000 10 0.01
```
Places 10 grid orders across 45000-55000 price range for automated trading.

### Interactive CLI

To use interactively for order entry:
```bash
python -m crypto_bot.cli --dry-run
```
Enter order information following the prompts. Remove `--dry-run` flag to place live testnet orders.

## Dry-Run vs Live Mode

All commands default to dry-run mode (simulation) for testing. Orders are checked and logged but not actually sent to the exchange.

To place actual orders on Binance Testnet, include the `--live` flag:
```bash
python src/market_orders.py BTCUSDT BUY 0.01 --live
```

## Logging

All bot activity is recorded to `logs/bot_logs.txt` such as:
- Order attempts
- API requests and responses
- Validation errors
- Execution results

View logs:
```bash
type logs\bot_logs.txt
```

## Project Structure

```
Trading Bot/
├── src/
│   ├── market_orders.py       # Execution of market orders
│   ├── limit_orders.py         # Execution of limit orders
│   └── advanced/
```
│       ├── stop_limit.py       # Stop-limit orders
│       ├── oco.py              # OCO orders
│       ├── twap.py             # TWAP strategy
│       └── grid.py             # Grid trading
├── crypto_bot/
│   ├── bot.py                  # Core bot logic
│   ├── cli.py                  # In-mode CLI
│   ├── config.py               # Configuration
│   └── logger.py               # Logging setup
│   ├── test_bot.py             # Test suite
│   └── requirements.txt        # Dependencies
└── logs/
    └── bot_logs.txt            # Activity logs
```

## Configuration

Modify `crypto_bot/config.py` to make the following configurable:
- API credentials
- Testnet base URL
- Retry settings
- Default symbols and quantities
- Log file path

## Error Handling

The bot has extensive error handling:
- Validating inputs before order submission
- Exponential backoff retries for API errors
- Extensive error logging for debugging
- Prominent error messages for invalid input

## Binance Testnet Setup

1. Go to https://testnet.binancefuture.com
2. Create a testnet account
3. Create API keys from account settings
4. Deposit test USDT in testnet account
5. Utilize generated API keys in bot setup

## Security Notes

- Never store actual API keys in version control
- Store credentials in environment variables
- Testnet keys carry no actual value but must be kept secure
- Test rigorously in dry-run mode first before live run
- Double-check all orders before finalizing in interactive mode

## Troubleshooting

**Import errors:**
Make sure to run commands in the project root directory.

**API errors:**
Check API keys are properly set and testnet account is funded.

**Connection issues:**
Check internet connection and Binance Testnet status.

**Order validation failures:**
Review error messages for particular validation failures (quantity, price, etc).

## Testing

Execute the entire test suite to check functionality:
```bash
python -m crypto_bot.test_bot
```

Tests:
- Placing market orders
- Placing limit orders
- Validation on all parameters
- Error handling conditions

## Support

For issues or queries on:
- Binance API: https://binance-docs.github.io/apidocs/futures/en/
- Python environment: Check Python 3.8+ installation
- Dependencies: Reinstall from requirements.txt

## License

This project is offered as-is for educational and testing purposes.

## Disclaimer

This bot is intended for use on Binance Futures Testnet alone. Use discretion and sound risk management when implementing for live trading. The authors disclaim responsibility for any financial losses resulting from use of this software.
