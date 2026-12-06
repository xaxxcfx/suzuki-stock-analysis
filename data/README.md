# Data Directory

This directory contains the stock data files.

## Files

### Raw Data
- `suzuki_stock_data.csv` - Primary dataset (Tokyo Stock Exchange: 7269.T)
- `suzuki_tokyo.csv` - Tokyo Stock Exchange data
- `suzuki_india_nse.csv` - NSE India (Maruti Suzuki)
- `suzuki_india_bse.csv` - BSE India (Maruti Suzuki)
- `suzuki_otc.csv` - OTC Markets data

### Processed Data
- `suzuki_stock_data_processed.csv` - Data with calculated technical indicators

## Data Schema

All CSV files follow this schema:

| Column | Description |
|--------|-------------|
| Date | Trading date |
| Open | Opening price |
| High | Highest price of the day |
| Low | Lowest price of the day |
| Close | Closing price |
| Volume | Trading volume |
| Dividends | Dividend payments |
| Stock Splits | Stock split events |
| Ticker | Stock ticker symbol |
| Exchange | Exchange name |

## Technical Indicators (Processed Data)

Additional columns in processed data:

| Column | Description |
|--------|-------------|
| SMA_20 | 20-day Simple Moving Average |
| SMA_50 | 50-day Simple Moving Average |
| SMA_200 | 200-day Simple Moving Average |
| EMA_12 | 12-day Exponential Moving Average |
| EMA_26 | 26-day Exponential Moving Average |
| RSI | Relative Strength Index |
| MACD | MACD line |
| MACD_Signal | MACD Signal line |
| MACD_Histogram | MACD Histogram |
| BB_Upper | Upper Bollinger Band |
| BB_Middle | Middle Bollinger Band (SMA 20) |
| BB_Lower | Lower Bollinger Band |
| BB_Width | Bollinger Band width |
| Daily_Return | Daily percentage return |
| Volatility | Annualized volatility |

## Data Source

All data is sourced from Yahoo Finance using the `yfinance` Python library.
