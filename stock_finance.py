"""
Yahoo Finance Stock Information Retrieval Script

This script connects to Yahoo Finance to retrieve stock data including:
- Current stock price and volume
- Balance sheet information
- Key financial metrics
- Historical price data
"""

import yfinance as yf
import pandas as pd
import os
from datetime import datetime, timedelta


def get_stock_price(ticker: str) -> dict:
    """
    Get current stock price and basic information.
    
    Args:
        ticker: Stock ticker symbol (e.g., 'AAPL', 'GOOGL', 'MSFT')
    
    Returns:
        Dictionary containing current stock information
    """
    stock = yf.Ticker(ticker)
    info = stock.info
    
    return {
        'ticker': ticker,
        'company_name': info.get('longName', 'N/A'),
        'current_price': info.get('currentPrice', info.get('regularMarketPrice', 'N/A')),
        'previous_close': info.get('previousClose', 'N/A'),
        'open': info.get('open', 'N/A'),
        'day_high': info.get('dayHigh', 'N/A'),
        'day_low': info.get('dayLow', 'N/A'),
        'volume': info.get('volume', 'N/A'),
        'market_cap': info.get('marketCap', 'N/A'),
        'currency': info.get('currency', 'USD')
    }


def get_balance_sheet(ticker: str) -> pd.DataFrame:
    """
    Get the balance sheet for a stock.
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        DataFrame containing balance sheet data
    """
    stock = yf.Ticker(ticker)
    balance_sheet = stock.balance_sheet
    return balance_sheet


def get_financial_metrics(ticker: str) -> dict:
    """
    Get key financial metrics for a stock.
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Dictionary containing key financial metrics
    """
    stock = yf.Ticker(ticker)
    info = stock.info
    
    return {
        'ticker': ticker,
        'total_assets': info.get('totalAssets', 'N/A'),
        'total_liabilities': info.get('totalLiabilities', 'N/A'),
        'total_equity': info.get('totalStockholderEquity', 'N/A'),
        'total_revenue': info.get('totalRevenue', 'N/A'),
        'net_income': info.get('netIncomeToCommon', 'N/A'),
        'earnings_per_share': info.get('trailingEps', 'N/A'),
        'price_to_earnings': info.get('trailingPE', 'N/A'),
        'dividend_yield': info.get('dividendYield', 'N/A'),
        'debt_to_equity': info.get('debtToEquity', 'N/A')
    }


def get_historical_data(ticker: str, period: str = "1mo") -> pd.DataFrame:
    """
    Get historical stock price data.
    
    Args:
        ticker: Stock ticker symbol
        period: Time period (valid: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
    
    Returns:
        DataFrame containing historical price data
    """
    stock = yf.Ticker(ticker)
    historical_data = stock.history(period=period)
    return historical_data


def generate_stock_report(ticker: str, period: str = "5d") -> str:
    """
    Generate stock report in Markdown format.
    
    Args:
        ticker: Stock ticker symbol
        period: Historical data period (default: "5d")
    
    Returns:
        Markdown formatted string
    """
    report = []
    report.append(f"# Stock Information for {ticker.upper()}")
    
    # Current Price
    report.append("\n## 📈 Current Stock Price")
    price_info = get_stock_price(ticker)
    
    # Format keys for nicer display
    formatted_price = {k.replace('_', ' ').title(): v for k, v in price_info.items() if k != 'ticker'}
    df_price = pd.DataFrame(list(formatted_price.items()), columns=['Metric', 'Value'])
    report.append(df_price.to_markdown(index=False))
    
    # Financial Metrics
    report.append("\n## 💰 Financial Metrics")
    metrics = get_financial_metrics(ticker)
    formatted_metrics = {k.replace('_', ' ').title(): v for k, v in metrics.items() if k != 'ticker'}
    df_metrics = pd.DataFrame(list(formatted_metrics.items()), columns=['Metric', 'Value'])
    report.append(df_metrics.to_markdown(index=False))
    
    # Balance Sheet
    report.append("\n## 📊 Balance Sheet (Latest)")
    try:
        balance_sheet = get_balance_sheet(ticker)
        if not balance_sheet.empty:
            # Get latest period (first column) and first 10 rows
            latest_bs = balance_sheet.iloc[:, 0].head(10)
            df_bs = pd.DataFrame({'Item': latest_bs.index, 'Value': latest_bs.values})
            report.append(df_bs.to_markdown(index=False))
        else:
            report.append("Balance sheet data not available")
    except Exception as e:
        report.append(f"Error retrieving balance sheet: {e}")
    
    # Historical Data Summary
    report.append(f"\n## 📉 Recent Historical Data (Period: {period})")
    try:
        historical = get_historical_data(ticker, period=period)
        if not historical.empty:
            report.append(historical[['Open', 'High', 'Low', 'Close', 'Volume']].to_markdown())
        else:
            report.append("Historical data not available")
    except Exception as e:
        report.append(f"Error retrieving historical data: {e}")
    
    report.append("\n---\n")
    return "\n".join(report)


if __name__ == "__main__":
    # Example usage
    tickers = ['AAPL', 'GOOGL', 'MSFT']
    
    print("Yahoo Finance Stock Data Retrieval")
    print("Enter stock ticker symbols (comma-separated). Press Enter for defaults (AAPL, GOOGL, MSFT):")
    user_input = input("> ").strip()
    
    if user_input:
        tickers = [t.strip().upper() for t in user_input.split(',')]
    
    print("Enter historical data period (e.g., 1d, 5d, 1mo, 1y, max) [default: 5d]:")
    period_input = input("> ").strip()
    period = period_input if period_input else "5d"
    
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)

    # Generate filename
    filename_tickers = "_".join(tickers).replace(',', '')
    filename = os.path.join("data", f"{filename_tickers}_{period}.md")
    
    print(f"\nGenerating report for {', '.join(tickers)}...")
    
    full_report = ""
    for ticker in tickers:
        try:
            report_section = generate_stock_report(ticker, period=period)
            full_report += report_section + "\n"
        except Exception as e:
            error_msg = f"\n❌ Error retrieving data for {ticker}: {e}\n"
            print(error_msg)
            full_report += error_msg

    # Save to file
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_report)
    
    print(f"\n✅ Report saved to: {filename}")
    
    # Also print to console
    print("\n" + "="*60 + "\n")
    print(full_report)
    print("="*60 + "\n")
