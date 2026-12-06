"""
Suzuki Stock Data Extraction Script

This script extracts historical stock data for Suzuki Motor Corporation
from Yahoo Finance using the yfinance library.
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import os

# Create data directory if it doesn't exist
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

# Suzuki Motor Corporation tickers on different exchanges
TICKERS = {
    'tokyo': '7269.T',      # Tokyo Stock Exchange
    'india_nse': 'SUZUKI.NS', # NSE India (Maruti Suzuki)
    'otc': 'SZKMY',         # OTC Markets (ADR)
    'india_bse': 'MARUTI.BO' # BSE India (Maruti Suzuki)
}

def extract_stock_data(ticker, period='max', interval='1d', name=''):
    """
    Extract stock data for a given ticker.

    Parameters:
    -----------
    ticker : str
        Stock ticker symbol
    period : str
        Period to download (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
    interval : str
        Data interval (1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo)
    name : str
        Descriptive name for the ticker

    Returns:
    --------
    pd.DataFrame
        Stock data with OHLCV columns
    """
    print(f"Extracting data for {name} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period, interval=interval)

        if df.empty:
            print(f"Warning: No data found for {ticker}")
            return None

        # Reset index to make Date a column
        df = df.reset_index()

        # Add metadata columns
        df['Ticker'] = ticker
        df['Exchange'] = name

        print(f"  - Downloaded {len(df)} rows")
        print(f"  - Date range: {df['Date'].min()} to {df['Date'].max()}")

        return df

    except Exception as e:
        print(f"Error extracting data for {ticker}: {str(e)}")
        return None

def save_data(df, filename):
    """Save DataFrame to CSV file."""
    filepath = os.path.join(DATA_DIR, filename)
    df.to_csv(filepath, index=False)
    print(f"  - Saved to: {filepath}")
    return filepath

def extract_all_data():
    """Extract data for all Suzuki tickers."""
    all_data = {}

    # Extract data for each ticker
    for exchange, ticker in TICKERS.items():
        df = extract_stock_data(ticker, period='max', interval='1d', name=exchange)
        if df is not None:
            all_data[exchange] = df
            # Save individual file
            save_data(df, f'suzuki_{exchange}.csv')

    # Also create a combined dataset with Tokyo data (primary)
    if 'tokyo' in all_data:
        save_data(all_data['tokyo'], 'suzuki_stock_data.csv')
        print("\n✓ Primary dataset saved: suzuki_stock_data.csv")

    # Summary
    print("\n" + "="*50)
    print("EXTRACTION SUMMARY")
    print("="*50)
    for name, df in all_data.items():
        print(f"{name:15s}: {len(df):>6} rows | {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")

    return all_data

if __name__ == "__main__":
    print("="*60)
    print("SUZUKI STOCK DATA EXTRACTION")
    print("="*60)
    print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    print()

    data = extract_all_data()

    print("\n" + "="*60)
    print(f"End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
