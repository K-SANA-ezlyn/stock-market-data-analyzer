import pandas as pd
import numpy as np


def clean_data(df):

    df.dropna(inplace=True)

    return df


def calculate_daily_returns(df):

    df['Daily Return'] = df['Close'].pct_change()

    return df


def calculate_moving_averages(df):

    df['MA20'] = df['Close'].rolling(window=20).mean()

    df['MA50'] = df['Close'].rolling(window=50).mean()

    return df


def calculate_volatility(df):

    volatility = df['Daily Return'].std()

    return volatility


def calculate_statistics(df):

    stats = {
        "Highest Price": float(df['High'].max()),
        "Lowest Price": float(df['Low'].min()),
        "Average Close": float(df['Close'].mean()),
        "Latest Close": float(df['Close'].iloc[-1])
    }

    return stats