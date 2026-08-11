from __future__ import annotations

import math


def _clamp(x: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return max(lo, min(hi, float(x)))


def _safe(value, default=0.0):
    try:
        if value is None:
            return default
        value = float(value)
        if math.isnan(value):
            return default
        return value
    except Exception:
        return default


def quality_score(info: dict) -> float:
    roe = _safe(info.get("returnOnEquity"))
    margin = _safe(info.get("profitMargins"))
    rev_growth = _safe(info.get("revenueGrowth"))
    earn_growth = _safe(info.get("earningsGrowth"))
    debt_to_equity = _safe(info.get("debtToEquity"), 80)

    score = 50
    score += min(max(roe, -0.1), 0.4) * 70
    score += min(max(margin, -0.1), 0.4) * 50
    score += min(max(rev_growth, -0.2), 0.4) * 35
    score += min(max(earn_growth, -0.3), 0.5) * 25
    score -= max(debt_to_equity - 80, 0) * 0.12

    return _clamp(score)


def valuation_score(info: dict) -> float:
    pe = _safe(info.get("trailingPE"), 25)
    pb = _safe(info.get("priceToBook"), 4)

    pe_score = 100 - max(pe - 10, 0) * 2.1
    if pe <= 0:
        pe_score = 35

    pb_score = 100 - max(pb - 1.5, 0) * 10

    return _clamp(pe_score * 0.68 + pb_score * 0.32)


def momentum_score(metrics: dict) -> float:
    score = 50
    score += metrics["return_1m"] * 85
    score += metrics["return_3m"] * 60
    score += metrics["return_6m"] * 35

    if metrics["price"] > metrics["sma20"]:
        score += 7
    else:
        score -= 7

    if metrics["price"] > metrics["sma50"]:
        score += 8
    else:
        score -= 8

    if metrics["price"] > metrics["sma200"]:
        score += 10
    else:
        score -= 10

    rsi = metrics["rsi"]
    if 48 <= rsi <= 68:
        score += 8
    elif rsi > 80:
        score -= 12
    elif rsi < 30:
        score -= 6

    return _clamp(score)


def risk_score(metrics: dict, info: dict) -> float:
    """
    Higher score = safer / lower observed market risk.
    """
    vol = metrics["volatility"]
    dd = abs(metrics["max_drawdown"])
    beta = _safe(info.get("beta"), 1.0)

    score = 100
    score -= max(vol - 0.12, 0) * 105
    score -= max(dd - 0.10, 0) * 70
    score -= max(beta - 1.0, 0) * 18

    return _clamp(score)


def score_stock(info: dict, metrics: dict) -> dict:
    quality = quality_score(info)
    valuation = valuation_score(info)
    momentum = momentum_score(metrics)
    risk = risk_score(metrics, info)

    overall = (
        quality * 0.30
        + valuation * 0.25
        + momentum * 0.25
        + risk * 0.20
    )

    if overall >= 75 and risk >= 45:
        action = "CONSIDER"
        tone = "positive"
    elif overall >= 58:
        action = "WATCH"
        tone = "amber"
    else:
        action = "AVOID / REVIEW"
        tone = "negative"

    return {
        "quality": round(quality, 1),
        "valuation": round(valuation, 1),
        "momentum": round(momentum, 1),
        "risk": round(risk, 1),
        "overall": round(overall, 1),
        "action": action,
        "tone": tone,
    }


def build_analysis(info: dict, metrics: dict, scores: dict) -> list[str]:
    points = []

    if scores["quality"] >= 70:
        points.append("Financial quality metrics are relatively strong.")
    elif scores["quality"] < 45:
        points.append("Financial quality metrics are weak or incomplete.")

    if scores["valuation"] >= 70:
        points.append("Valuation appears comparatively reasonable under this simplified model.")
    elif scores["valuation"] < 45:
        points.append("Valuation looks demanding under this simplified model.")

    if metrics["price"] > metrics["sma50"]:
        points.append("Price is above the 50-day moving average, supporting positive medium-term momentum.")
    else:
        points.append("Price is below the 50-day moving average, which weakens the technical trend.")

    if metrics["rsi"] > 75:
        points.append("RSI is elevated, so short-term price extension risk is higher.")
    elif metrics["rsi"] < 30:
        points.append("RSI is depressed; this can indicate weakness or a potential oversold condition.")
    else:
        points.append("RSI is not currently at an extreme level.")

    if scores["risk"] < 45:
        points.append("Observed volatility/drawdown risk is elevated, so position sizing deserves extra caution.")
    else:
        points.append("Observed market risk is moderate under the current volatility/drawdown model.")

    return points
