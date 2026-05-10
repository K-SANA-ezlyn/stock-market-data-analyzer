def generate_report(ticker, stats, volatility):

    report = f"""
========================================
STOCK MARKET ANALYSIS REPORT
========================================

Ticker: {ticker}

Highest Price: {stats['Highest Price']}

Lowest Price: {stats['Lowest Price']}

Average Closing Price: {stats['Average Close']}

Latest Closing Price: {stats['Latest Close']}

Volatility: {volatility}

========================================
"""

    return report