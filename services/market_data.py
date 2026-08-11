from __future__ import annotations

from datetime import datetime
import numpy as np
import pandas as pd


def _demo_data(ticker: str, days: int = 260) -> tuple[pd.DataFrame, dict]:
    """Create realistic-looking deterministic demo data."""
    seed = abs(hash(ticker.upper())) % (2**32)
    rng = np.random.default_rng(seed)

    end = pd.Timestamp.today().normalize()
    dates = pd.bdate_range(end=end, periods=days)

    base = 70 + (seed % 160)
    daily_ret = rng.normal(0.00055, 0.018, len(dates))
    close = base * np.exp(np.cumsum(daily_ret))

    gap = rng.normal(0, 0.004, len(dates))
    open_ = close * (1 + gap)
    high = np.maximum(open_, close) * (1 + rng.uniform(0.002, 0.018, len(dates)))
    low = np.minimum(open_, close) * (1 - rng.uniform(0.002, 0.018, len(dates)))
    volume = rng.integers(2_000_000, 55_000_000, len(dates))

    df = pd.DataFrame(
        {
            "Open": open_,
            "High": high,
            "Low": low,
            "Close": close,
            "Volume": volume,
        },
        index=dates,
    )

    info = {
        "symbol": ticker.upper(),
        "shortName": f"{ticker.upper()} Demo Company",
        "currency": "USD",
        "sector": "Technology",
        "industry": "Software",
        "marketCap": float(25_000_000_000 + seed % 2_000_000_000_000),
        "trailingPE": float(12 + seed % 38),
        "priceToBook": float(1.3 + (seed % 90) / 10),
        "returnOnEquity": float(0.08 + (seed % 24) / 100),
        "profitMargins": float(0.07 + (seed % 25) / 100),
        "revenueGrowth": float(-0.03 + (seed % 30) / 100),
        "earningsGrowth": float(-0.05 + (seed % 40) / 100),
        "debtToEquity": float(15 + seed % 130),
        "beta": float(0.7 + (seed % 120) / 100),
        "dividendYield": float((seed % 45) / 1000),
        "fiftyTwoWeekHigh": float(df["High"].tail(252).max()),
        "fiftyTwoWeekLow": float(df["Low"].tail(252).min()),
        "_source": "DEMO FALLBACK",
    }
    return df, info


def load_market_data(ticker: str, period: str = "1y") -> tuple[pd.DataFrame, dict]:
    """
    Fetch price history and basic company information.
    Falls back to deterministic demo data if the network/provider is unavailable.
    """
    ticker = ticker.strip().upper()

    try:
        import yfinance as yf

        obj = yf.Ticker(ticker)
        hist = obj.history(period=period, auto_adjust=False)

        if hist is None or hist.empty or "Close" not in hist.columns:
            return _demo_data(ticker)

        hist = hist[["Open", "High", "Low", "Close", "Volume"]].copy()
        hist = hist.dropna(subset=["Close"])

        try:
            info = obj.info or {}
        except Exception:
            info = {}

        info["symbol"] = ticker
        info["_source"] = "YAHOO FINANCE"

        # Fill a few fields from the price history if unavailable.
        if info.get("fiftyTwoWeekHigh") is None:
            info["fiftyTwoWeekHigh"] = float(hist["High"].tail(252).max())
        if info.get("fiftyTwoWeekLow") is None:
            info["fiftyTwoWeekLow"] = float(hist["Low"].tail(252).min())

        return hist, info

    except Exception:
        return _demo_data(ticker)


def get_snapshot(df: pd.DataFrame, info: dict) -> dict:
    last = float(df["Close"].iloc[-1])
    previous = float(df["Close"].iloc[-2]) if len(df) > 1 else last
    change = last - previous
    change_pct = (change / previous * 100) if previous else 0.0

    return {
        "ticker": info.get("symbol", ""),
        "name": info.get("shortName") or info.get("longName") or info.get("symbol", ""),
        "price": last,
        "change": change,
        "change_pct": change_pct,
        "currency": info.get("currency", "USD"),
        "source": info.get("_source", ""),
        "updated": datetime.now().strftime("%H:%M:%S"),
    }
