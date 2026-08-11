from __future__ import annotations

import numpy as np
import pandas as pd


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    out["SMA20"] = out["Close"].rolling(20).mean()
    out["SMA50"] = out["Close"].rolling(50).mean()
    out["SMA200"] = out["Close"].rolling(200).mean()

    delta = out["Close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1/14, min_periods=14, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1/14, min_periods=14, adjust=False).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)
    out["RSI"] = 100 - (100 / (1 + rs))
    out["RSI"] = out["RSI"].fillna(50)

    out["Return"] = out["Close"].pct_change()
    out["Volatility20"] = out["Return"].rolling(20).std() * np.sqrt(252)

    rolling_max = out["Close"].cummax()
    out["Drawdown"] = out["Close"] / rolling_max - 1

    return out


def calculate_metrics(df: pd.DataFrame) -> dict:
    df = add_indicators(df)

    last = df.iloc[-1]
    price = float(last["Close"])

    r1m = (price / float(df["Close"].iloc[-22]) - 1) if len(df) >= 22 else 0.0
    r3m = (price / float(df["Close"].iloc[-64]) - 1) if len(df) >= 64 else 0.0
    r6m = (price / float(df["Close"].iloc[-127]) - 1) if len(df) >= 127 else 0.0

    vol = float(df["Return"].tail(60).std() * np.sqrt(252))
    max_dd = float(df["Drawdown"].min())

    return {
        "price": price,
        "sma20": float(last["SMA20"]) if not pd.isna(last["SMA20"]) else price,
        "sma50": float(last["SMA50"]) if not pd.isna(last["SMA50"]) else price,
        "sma200": float(last["SMA200"]) if not pd.isna(last["SMA200"]) else price,
        "rsi": float(last["RSI"]),
        "return_1m": float(r1m),
        "return_3m": float(r3m),
        "return_6m": float(r6m),
        "volatility": vol,
        "max_drawdown": max_dd,
        "volume": float(last["Volume"]),
    }
