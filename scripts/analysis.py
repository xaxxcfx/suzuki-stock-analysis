"""
Suzuki Stock Data Analysis Script

This script performs comprehensive analysis on Suzuki stock data including:
- Descriptive statistics
- Technical indicators (SMA, EMA, RSI, MACD)
- Volatility analysis
- Trend analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Set style for better plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Directories
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'outputs')
IMAGES_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'images')

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)

def load_data(filename='suzuki_stock_data.csv'):
    """Load stock data from CSV."""
    filepath = os.path.join(DATA_DIR, filename)
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def calculate_moving_averages(df, windows=[20, 50, 200]):
    """Calculate Simple Moving Averages."""
    for window in windows:
        df[f'SMA_{window}'] = df['Close'].rolling(window=window).mean()
    return df

def calculate_ema(df, spans=[12, 26]):
    """Calculate Exponential Moving Averages."""
    for span in spans:
        df[f'EMA_{span}'] = df['Close'].ewm(span=span, adjust=False).mean()
    return df

def calculate_rsi(df, period=14):
    """Calculate Relative Strength Index."""
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    return df

def calculate_macd(df, fast=12, slow=26, signal=9):
    """Calculate MACD (Moving Average Convergence Divergence)."""
    ema_fast = df['Close'].ewm(span=fast, adjust=False).mean()
    ema_slow = df['Close'].ewm(span=slow, adjust=False).mean()
    df['MACD'] = ema_fast - ema_slow
    df['MACD_Signal'] = df['MACD'].ewm(span=signal, adjust=False).mean()
    df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
    return df

def calculate_bollinger_bands(df, window=20, num_std=2):
    """Calculate Bollinger Bands."""
    df['BB_Middle'] = df['Close'].rolling(window=window).mean()
    df['BB_Std'] = df['Close'].rolling(window=window).std()
    df['BB_Upper'] = df['BB_Middle'] + (df['BB_Std'] * num_std)
    df['BB_Lower'] = df['BB_Middle'] - (df['BB_Std'] * num_std)
    df['BB_Width'] = df['BB_Upper'] - df['BB_Lower']
    return df

def calculate_volatility(df, window=30):
    """Calculate rolling volatility."""
    df['Daily_Return'] = df['Close'].pct_change()
    df['Volatility'] = df['Daily_Return'].rolling(window=window).std() * np.sqrt(252)
    return df

def descriptive_stats(df):
    """Generate descriptive statistics."""
    stats = {
        'Total_Days': len(df),
        'Start_Date': df['Date'].min().strftime('%Y-%m-%d'),
        'End_Date': df['Date'].max().strftime('%Y-%m-%d'),
        'Highest_Price': df['High'].max(),
        'Lowest_Price': df['Low'].min(),
        'Avg_Volume': df['Volume'].mean(),
        'Max_Volume': df['Volume'].max(),
        'Avg_Close': df['Close'].mean(),
        'Price_Range': df['High'].max() - df['Low'].min(),
        'Total_Return': ((df['Close'].iloc[-1] / df['Close'].iloc[0]) - 1) * 100
    }
    return stats

def plot_price_with_ma(df):
    """Plot price with moving averages."""
    fig, ax = plt.subplots(figsize=(14, 7))

    ax.plot(df['Date'], df['Close'], label='Close Price', linewidth=1.5, color='black')
    ax.plot(df['Date'], df['SMA_20'], label='SMA 20', linewidth=1, alpha=0.8)
    ax.plot(df['Date'], df['SMA_50'], label='SMA 50', linewidth=1, alpha=0.8)
    ax.plot(df['Date'], df['SMA_200'], label='SMA 200', linewidth=1.5, alpha=0.8)

    ax.set_title('Suzuki Stock Price with Moving Averages', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Price (JPY)', fontsize=12)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(IMAGES_DIR, 'price_with_ma.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: price_with_ma.png")

def plot_volume(df):
    """Plot volume over time."""
    fig, ax = plt.subplots(figsize=(14, 5))

    colors = ['green' if df['Close'].iloc[i] > df['Open'].iloc[i] else 'red'
              for i in range(len(df))]

    ax.bar(df['Date'], df['Volume'], color=colors, alpha=0.6, width=1)
    ax.set_title('Suzuki Trading Volume', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Volume', fontsize=12)
    ax.grid(True, alpha=0.3)

    # Format y-axis to show volume in millions
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e6:.0f}M'))

    plt.tight_layout()
    plt.savefig(os.path.join(IMAGES_DIR, 'volume.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: volume.png")

def plot_rsi(df):
    """Plot RSI indicator."""
    fig, ax = plt.subplots(figsize=(14, 5))

    ax.plot(df['Date'], df['RSI'], label='RSI', color='purple', linewidth=1.5)
    ax.axhline(y=70, color='r', linestyle='--', alpha=0.5, label='Overbought (70)')
    ax.axhline(y=30, color='g', linestyle='--', alpha=0.5, label='Oversold (30)')
    ax.fill_between(df['Date'], 30, 70, alpha=0.1, color='blue')

    ax.set_title('Relative Strength Index (RSI)', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('RSI', fontsize=12)
    ax.set_ylim(0, 100)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(IMAGES_DIR, 'rsi.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: rsi.png")

def plot_macd(df):
    """Plot MACD indicator."""
    fig, ax = plt.subplots(figsize=(14, 5))

    ax.plot(df['Date'], df['MACD'], label='MACD', color='blue', linewidth=1.5)
    ax.plot(df['Date'], df['MACD_Signal'], label='Signal', color='red', linewidth=1.5)

    # MACD Histogram
    colors = ['green' if val > 0 else 'red' for val in df['MACD_Histogram']]
    ax.bar(df['Date'], df['MACD_Histogram'], color=colors, alpha=0.5, width=1, label='Histogram')

    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax.set_title('MACD (Moving Average Convergence Divergence)', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('MACD', fontsize=12)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(IMAGES_DIR, 'macd.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: macd.png")

def plot_bollinger_bands(df):
    """Plot Bollinger Bands."""
    fig, ax = plt.subplots(figsize=(14, 7))

    ax.plot(df['Date'], df['Close'], label='Close Price', color='black', linewidth=1.5)
    ax.plot(df['Date'], df['BB_Upper'], label='Upper Band', color='red', linewidth=1, alpha=0.7)
    ax.plot(df['Date'], df['BB_Lower'], label='Lower Band', color='green', linewidth=1, alpha=0.7)
    ax.plot(df['Date'], df['BB_Middle'], label='Middle Band (SMA 20)', color='blue', linewidth=1, alpha=0.7)

    ax.fill_between(df['Date'], df['BB_Lower'], df['BB_Upper'], alpha=0.1, color='blue')

    ax.set_title('Bollinger Bands', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Price (JPY)', fontsize=12)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(IMAGES_DIR, 'bollinger_bands.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: bollinger_bands.png")

def plot_daily_returns(df):
    """Plot daily returns distribution."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))

    # Returns over time
    ax1.plot(df['Date'], df['Daily_Return'] * 100, color='blue', alpha=0.7, linewidth=0.8)
    ax1.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax1.set_title('Daily Returns Over Time', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Daily Return (%)')
    ax1.grid(True, alpha=0.3)

    # Returns distribution
    ax2.hist(df['Daily_Return'].dropna() * 100, bins=100, color='skyblue', alpha=0.7, edgecolor='black')
    ax2.axvline(x=df['Daily_Return'].mean() * 100, color='red', linestyle='--', label=f'Mean: {df["Daily_Return"].mean()*100:.2f}%')
    ax2.set_title('Daily Returns Distribution', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Daily Return (%)')
    ax2.set_ylabel('Frequency')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(IMAGES_DIR, 'daily_returns.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: daily_returns.png")

def plot_yearly_performance(df):
    """Plot yearly performance comparison."""
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month

    yearly_returns = []
    years = sorted(df['Year'].unique())

    for year in years:
        year_data = df[df['Year'] == year]
        if len(year_data) > 1:
            start_price = year_data['Close'].iloc[0]
            end_price = year_data['Close'].iloc[-1]
            returns = ((end_price / start_price) - 1) * 100
            yearly_returns.append(returns)
        else:
            yearly_returns.append(0)

    fig, ax = plt.subplots(figsize=(12, 6))
    colors = ['green' if r > 0 else 'red' for r in yearly_returns]
    bars = ax.bar(years, yearly_returns, color=colors, alpha=0.7, edgecolor='black')

    ax.axhline(y=0, color='black', linestyle='-', linewidth=1)
    ax.set_title('Yearly Returns (%)', fontsize=16, fontweight='bold')
    ax.set_xlabel('Year')
    ax.set_ylabel('Annual Return (%)')
    ax.grid(True, alpha=0.3, axis='y')

    # Add value labels on bars
    for bar, val in zip(bars, yearly_returns):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + (1 if height > 0 else -3),
                f'{val:.1f}%', ha='center', va='bottom' if height > 0 else 'top', fontsize=9)

    plt.tight_layout()
    plt.savefig(os.path.join(IMAGES_DIR, 'yearly_performance.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: yearly_performance.png")

def run_analysis():
    """Run complete analysis pipeline."""
    print("="*60)
    print("SUZUKI STOCK DATA ANALYSIS")
    print("="*60)
    print()

    # Load data
    print("Loading data...")
    df = load_data()
    print(f"  ✓ Loaded {len(df)} rows")
    print()

    # Calculate indicators
    print("Calculating technical indicators...")
    df = calculate_moving_averages(df)
    df = calculate_ema(df)
    df = calculate_rsi(df)
    df = calculate_macd(df)
    df = calculate_bollinger_bands(df)
    df = calculate_volatility(df)
    print("  ✓ All indicators calculated")
    print()

    # Generate descriptive statistics
    print("Generating statistics...")
    stats = descriptive_stats(df)
    print()
    print("-"*40)
    print("DESCRIPTIVE STATISTICS")
    print("-"*40)
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"{key:20s}: {value:>15,.2f}")
        else:
            print(f"{key:20s}: {value:>15}")
    print("-"*40)
    print()

    # Save processed data
    output_path = os.path.join(DATA_DIR, 'suzuki_stock_data_processed.csv')
    df.to_csv(output_path, index=False)
    print(f"✓ Processed data saved: {output_path}")
    print()

    # Generate plots
    print("Generating visualizations...")
    plot_price_with_ma(df)
    plot_volume(df)
    plot_rsi(df)
    plot_macd(df)
    plot_bollinger_bands(df)
    plot_daily_returns(df)
    plot_yearly_performance(df)
    print()

    print("="*60)
    print("ANALYSIS COMPLETE")
    print(f"Images saved to: {IMAGES_DIR}")
    print("="*60)

    return df, stats

if __name__ == "__main__":
    df, stats = run_analysis()
