from __future__ import annotations

import numpy as np
import pandas as pd


def demo_portfolio_curve(start_value: float = 25000, days: int = 180) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    dates = pd.bdate_range(end=pd.Timestamp.today(), periods=days)

    returns = rng.normal(0.00055, 0.0075, days)
    equity = start_value * np.cumprod(1 + returns)

    benchmark_returns = rng.normal(0.00040, 0.0064, days)
    benchmark = start_value * np.cumprod(1 + benchmark_returns)

    return pd.DataFrame(
        {
            "Date": dates,
            "Portfolio": equity,
            "Benchmark": benchmark,
        }
    )


def demo_watchlist() -> pd.DataFrame:
    return pd.DataFrame(
        [
            ["NVDA", 82, "CONSIDER", 74, 84, 55],
            ["MSFT", 79, "CONSIDER", 83, 72, 78],
            ["AAPL", 70, "WATCH", 78, 59, 73],
            ["AMZN", 68, "WATCH", 76, 69, 61],
            ["GOOGL", 77, "CONSIDER", 81, 74, 70],
            ["JPM", 71, "WATCH", 79, 63, 77],
            ["PETR4.SA", 64, "WATCH", 65, 66, 58],
            ["VALE3.SA", 56, "AVOID / REVIEW", 62, 43, 66],
        ],
        columns=["Ticker", "Score", "Research Signal", "Quality", "Momentum", "Risk"],
    )


def market_map_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "Ticker": ["NVDA", "MSFT", "AAPL", "AMZN", "GOOGL", "JPM", "META", "PETR4.SA", "VALE3.SA"],
            "Momentum": [84, 72, 59, 69, 74, 63, 81, 66, 43],
            "Risk": [55, 78, 73, 61, 70, 77, 52, 58, 66],
            "Score": [82, 79, 70, 68, 77, 71, 78, 64, 56],
            "Size": [95, 90, 88, 84, 82, 62, 76, 54, 50],
        }
    )
