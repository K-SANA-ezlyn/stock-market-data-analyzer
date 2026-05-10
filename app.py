import streamlit as st
import pandas as pd
import os

from src.fetch_data import fetch_stock_data
from src.analysis import (
    clean_data,
    calculate_daily_returns,
    calculate_moving_averages,
    calculate_volatility,
    calculate_statistics
)

from src.visualization import (
    closing_price_chart,
    moving_average_chart,
    returns_distribution_chart
)

from src.report_generator import generate_report


# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="Stock Market Data Analyzer",
    layout="wide"
)

# ------------------------------------------------
# TITLE
# ------------------------------------------------

st.title("📈 Stock Market Data Analyzer")

st.markdown("""
Analyze stock trends, returns, volatility, and moving averages using Python.
""")

# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

st.sidebar.header("User Input")

ticker = st.sidebar.text_input(
    "Enter Stock Ticker",
    "AAPL"
)

start_date = st.sidebar.date_input(
    "Start Date",
    pd.to_datetime("2023-01-01")
)

end_date = st.sidebar.date_input(
    "End Date",
    pd.to_datetime("today")
)

# ------------------------------------------------
# FETCH DATA
# ------------------------------------------------

df = fetch_stock_data(
    ticker,
    start_date,
    end_date
)

# ------------------------------------------------
# CLEAN DATA
# ------------------------------------------------

df = clean_data(df)

# ------------------------------------------------
# ANALYSIS
# ------------------------------------------------

df = calculate_daily_returns(df)

df = calculate_moving_averages(df)

volatility = calculate_volatility(df)

stats = calculate_statistics(df)

# ------------------------------------------------
# SHOW DATA
# ------------------------------------------------

st.subheader("Stock Dataset")

st.dataframe(df.head())

# ------------------------------------------------
# METRICS
# ------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Highest Price",
    round(stats["Highest Price"], 2)
)

col2.metric(
    "Lowest Price",
    round(stats["Lowest Price"], 2)
)

col3.metric(
    "Average Close",
    round(stats["Average Close"], 2)
)

col4.metric(
    "Volatility",
    round(volatility, 5)
)

# ------------------------------------------------
# CHARTS
# ------------------------------------------------

st.subheader("Closing Price Trend")

fig1 = closing_price_chart(df, ticker)

st.plotly_chart(fig1, use_container_width=True)

# ------------------------------------------------

st.subheader("Moving Average Analysis")

fig2 = moving_average_chart(df, ticker)

st.plotly_chart(fig2, use_container_width=True)

# ------------------------------------------------

st.subheader("Returns Distribution")

fig3 = returns_distribution_chart(df)

st.plotly_chart(fig3, use_container_width=True)

# ------------------------------------------------
# REPORT
# ------------------------------------------------

st.subheader("Final Analysis Report")

report = generate_report(
    ticker,
    stats,
    volatility
)

st.text(report)

# ------------------------------------------------
# SAVE REPORT TO FILE
# ------------------------------------------------

BASE_DIR = os.path.dirname(__file__)

REPORTS_DIR = os.path.join(
    BASE_DIR,
    "outputs",
    "reports"
)

os.makedirs(REPORTS_DIR, exist_ok=True)

report_path = os.path.join(
    REPORTS_DIR,
    "summary_report.txt"
)

with open(report_path, "w") as file:

    file.write(report)
# ------------------------------------------------
# DOWNLOAD REPORT
# ------------------------------------------------

st.download_button(
    label="Download Report",
    data=report,
    file_name="stock_report.txt",
    mime="text/plain"
)