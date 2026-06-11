# Binance Futures Testnet Trading Bot

## Overview

This project is a Python-based trading bot developed for Binance Futures Testnet (USDT-M). The application allows users to place MARKET and LIMIT orders through a command-line interface while implementing input validation, logging, and error handling.

## Features

* Place MARKET orders
* Place LIMIT orders
* Supports BUY and SELL sides
* Command-line interface using argparse
* Input validation
* Logging of API requests, responses, and errors
* Exception handling for invalid inputs and API failures
* Binance Futures Testnet integration

## Project Structure

trading_bot/

├── bot/

│   ├── **init**.py

│   ├── client.py

│   ├── orders.py

│   ├── validators.py

│   └── logging_config.py

├── cli.py

├── README.md

├── requirements.txt

└── logs/

```
└── trading_bot.log
```

## Requirements

* Python 3.x
* python-binance
* python-dotenv

## Installation

1. Clone the repository

2. Install dependencies

pip install -r requirements.txt

3. Create a .env file

API_KEY=your_api_key

API_SECRET=your_api_secret

## Running the Application

### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order

python cli.py --symbol SELL --side SELL --type LIMIT --quantity 0.001 --price 100000

## Example Output

ORDER SUMMARY

Order ID: 123456789

Status: NEW

Executed Qty: 0.0000

SUCCESS

## Logging

All API requests, responses, and errors are recorded in:

logs/trading_bot.log

## Assumptions

* User has a Binance Futures Testnet account.
* API credentials are stored in a .env file.
* Testnet environment is used for all trading activities.
* Sufficient virtual balance is available in the Testnet account.

## Author

Swapnali Kamble
