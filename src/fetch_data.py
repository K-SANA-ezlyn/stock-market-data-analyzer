import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker, start_date, end_date):

    # Download stock data
    data = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        auto_adjust=False
    )

    # Reset index
    data.reset_index(inplace=True)

    # -----------------------------------------
    # FIX MULTI-INDEX COLUMNS
    # -----------------------------------------

    if isinstance(data.columns, pd.MultiIndex):

        data.columns = [
            col[0] if col[1] == '' else col[0]
            for col in data.columns
        ]

    # Remove duplicate columns if any
    data = data.loc[:, ~data.columns.duplicated()]

    return data


def load_csv_data(file_path):

    data = pd.read_csv(file_path)

    return data