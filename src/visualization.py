import os
import plotly.graph_objects as go
import plotly.express as px


# ------------------------------------------------
# CREATE OUTPUT DIRECTORY
# ------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

CHARTS_DIR = os.path.join(
    BASE_DIR,
    "outputs",
    "charts"
)

os.makedirs(CHARTS_DIR, exist_ok=True)


# ------------------------------------------------
# CLOSING PRICE CHART
# ------------------------------------------------

def closing_price_chart(df, ticker):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df['Date'],
            y=df['Close'],
            mode='lines',
            name='Close Price'
        )
    )

    fig.update_layout(
        title=f"{ticker} Closing Price",
        template="plotly_dark"
    )

    # SAVE IMAGE
    fig.write_image(
        os.path.join(
            CHARTS_DIR,
            "closing_price_chart.png"
        )
    )

    return fig


# ------------------------------------------------
# MOVING AVERAGE CHART
# ------------------------------------------------

def moving_average_chart(df, ticker):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df['Date'],
            y=df['Close'],
            mode='lines',
            name='Close Price'
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df['Date'],
            y=df['MA20'],
            mode='lines',
            name='MA20'
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df['Date'],
            y=df['MA50'],
            mode='lines',
            name='MA50'
        )
    )

    fig.update_layout(
        title=f"{ticker} Moving Average Analysis",
        template="plotly_dark"
    )

    # SAVE IMAGE
    fig.write_image(
        os.path.join(
            CHARTS_DIR,
            "moving_average_chart.png"
        )
    )

    return fig


# ------------------------------------------------
# RETURNS DISTRIBUTION
# ------------------------------------------------

def returns_distribution_chart(df):

    returns_data = df['Daily Return'].dropna()

    fig = px.histogram(
        x=returns_data,
        nbins=50,
        title="Daily Returns Distribution",
        template="plotly_dark"
    )

    # SAVE IMAGE
    fig.write_image(
        os.path.join(
            CHARTS_DIR,
            "returns_distribution_chart.png"
        )
    )

    return fig