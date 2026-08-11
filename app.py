from __future__ import annotations

import streamlit as st
import pandas as pd

from components.ui import load_css, kpi_card, metric_rows, research_signal_box
from components.charts import price_chart, score_radar, portfolio_chart, market_map, gauge
from services.market_data import load_market_data, get_snapshot
from services.indicators import add_indicators, calculate_metrics
from services.scoring import score_stock, build_analysis
from services.portfolio import demo_portfolio_curve, demo_watchlist, market_map_data


st.set_page_config(
    page_title="Stock Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()


@st.cache_data(ttl=900, show_spinner=False)
def get_data(ticker: str, period: str):
    return load_market_data(ticker, period)


def signal_bot_state(scores: dict, metrics: dict) -> tuple[str, str, str]:
    """
    Educational research signal only.
    It does NOT place trades and should not be treated as financial advice.
    """
    trend_positive = metrics["price"] > metrics["sma20"] and metrics["price"] > metrics["sma50"]
    trend_negative = metrics["price"] < metrics["sma20"] and metrics["price"] < metrics["sma50"]

    if scores["overall"] >= 72 and scores["risk"] >= 42 and trend_positive and metrics["rsi"] < 75:
        return "BUY", "bot-buy", "Score + trend conditions are currently constructive."
    if scores["overall"] < 48 or (trend_negative and scores["momentum"] < 42):
        return "SELL / REDUCE", "bot-sell", "Weak score or trend conditions currently dominate."
    return "HOLD / WATCH", "bot-hold", "Signals are mixed; wait for stronger confirmation."


# ----------------------------
# Sidebar
# ----------------------------
with st.sidebar:
    st.markdown("## ◈ STOCK INTELLIGENCE")
    st.caption("Research dashboard · Python + Streamlit")
    st.markdown("---")

    ticker = st.text_input("Ticker", value="NVDA").strip().upper()
    period = st.selectbox(
        "History",
        ["6mo", "1y", "2y", "5y"],
        index=1,
    )

    st.caption("Brazilian tickers normally use `.SA`, e.g. PETR4.SA.")
    st.markdown("---")

    portfolio_value = st.number_input(
        "Portfolio value",
        min_value=1000.0,
        value=25000.0,
        step=1000.0,
    )

    max_position = st.slider(
        "Maximum single-stock allocation",
        min_value=1,
        max_value=20,
        value=8,
        step=1,
        format="%d%%",
    )

    st.markdown("---")
    st.markdown(
        """
        <div class="small-muted">
        <b>Purpose:</b> research and decision support.<br><br>
        Signals shown here are not personalised financial advice.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ----------------------------
# Load data
# ----------------------------
df, info = get_data(ticker, period)
df = add_indicators(df)
snapshot = get_snapshot(df, info)
metrics = calculate_metrics(df)
scores = score_stock(info, metrics)
analysis_points = build_analysis(info, metrics, scores)
bot_signal, bot_class, bot_reason = signal_bot_state(scores, metrics)

currency = snapshot["currency"] or "USD"
change_class = "positive" if snapshot["change_pct"] >= 0 else "negative"
arrow = "▲" if snapshot["change_pct"] >= 0 else "▼"

market_cap = info.get("marketCap")
if market_cap:
    if market_cap >= 1_000_000_000_000:
        market_cap_text = f"{market_cap/1_000_000_000_000:.2f}T"
    elif market_cap >= 1_000_000_000:
        market_cap_text = f"{market_cap/1_000_000_000:.1f}B"
    else:
        market_cap_text = f"{market_cap/1_000_000:.0f}M"
else:
    market_cap_text = "N/A"

position_cap = portfolio_value * max_position / 100


# ----------------------------
# Header
# ----------------------------
st.markdown(
    f"""
    <div class="hero-shell">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:20px;">
            <div>
                <div class="hero-title">◈ STOCK INTELLIGENCE // {ticker}</div>
                <div class="hero-sub">
                    {snapshot["name"]} · Quantitative research · Technical signals · Risk scoring
                </div>
            </div>
            <div style="text-align:right;">
                <div style="font-size:1.7rem;font-weight:900;">{snapshot["price"]:,.2f}</div>
                <div class="{change_class}" style="font-weight:800;">{arrow} {snapshot["change_pct"]:+.2f}% {currency}</div>
                <div style="font-size:.72rem;margin-top:4px;">
                    <span class="live-dot"></span>{snapshot["source"]} · {snapshot["updated"]}
                </div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

bot_col, warn_col = st.columns([1.15, 2.85])

with bot_col:
    st.markdown(
        f"""
        <div class="signal-bot">
            <div class="bot-name">◉ SIGNAL BOT // RESEARCH MODE</div>
            <div class="bot-signal {bot_class}">{bot_signal}</div>
            <div style="font-size:.78rem;margin-top:5px;">{bot_reason}</div>
            <div class="bot-stream">
                <span class="bot-chip bot-buy">BUY</span>
                <span class="bot-chip bot-hold">HOLD</span>
                <span class="bot-chip bot-sell">SELL</span>
                <span class="bot-chip bot-buy">BUY</span>
                <span class="bot-chip bot-hold">HOLD</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with warn_col:
    st.markdown(
        """
        <div class="risk-warning">
            <b>⚠ EDUCATIONAL / RESEARCH TOOL — NOT FINANCIAL ADVICE.</b><br>
            The BUY / HOLD / SELL labels are simplified quantitative research signals, not personalised investment
            recommendations and not automatic trading instructions. Stocks can be highly volatile, prices can move
            quickly in either direction, and you can lose some or all of the capital invested.
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------
# KPI strip
# ----------------------------
c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    kpi_card(
        "Investment Score",
        f'{scores["overall"]:.1f}/100',
        scores["action"],
        "green" if scores["overall"] >= 70 else "",
    )
with c2:
    kpi_card(
        "Momentum",
        f'{scores["momentum"]:.0f}/100',
        f'RSI {metrics["rsi"]:.1f}',
        "cyan",
    )
with c3:
    kpi_card(
        "Observed Risk",
        f'{scores["risk"]:.0f}/100',
        "Higher = lower observed risk",
    )
with c4:
    kpi_card(
        "Market Cap",
        market_cap_text,
        info.get("sector") or "Sector unavailable",
    )
with c5:
    kpi_card(
        "Position Cap",
        f'{position_cap:,.0f}',
        f'{max_position}% of portfolio · {currency}',
        "red" if max_position > 12 else "",
    )

st.markdown("<br>", unsafe_allow_html=True)


# ----------------------------
# Main trading-style row
# ----------------------------
left, center, right = st.columns([1.08, 2.65, 1.15])

with left:
    st.markdown('<div class="section-title">Signal Engine</div>', unsafe_allow_html=True)
    research_signal_box(scores, metrics)
    st.plotly_chart(gauge(scores["overall"]), use_container_width=True, config={"displayModeBar": False})

with center:
    st.markdown('<div class="section-title">Price / Volume Terminal</div>', unsafe_allow_html=True)
    st.plotly_chart(price_chart(df.tail(180), ticker), use_container_width=True, config={"displayModeBar": False})

with right:
    st.markdown('<div class="section-title">Factor Matrix</div>', unsafe_allow_html=True)
    rows = [
        ("Quality", f'{scores["quality"]:.1f}/100'),
        ("Valuation", f'{scores["valuation"]:.1f}/100'),
        ("Momentum", f'{scores["momentum"]:.1f}/100'),
        ("Risk", f'{scores["risk"]:.1f}/100'),
        ("1M return", f'{metrics["return_1m"]*100:+.1f}%'),
        ("3M return", f'{metrics["return_3m"]*100:+.1f}%'),
        ("Volatility", f'{metrics["volatility"]*100:.1f}%'),
        ("Max drawdown", f'{metrics["max_drawdown"]*100:.1f}%'),
    ]
    st.markdown(
        f'<div class="neon-card">{metric_rows(rows)}</div>',
        unsafe_allow_html=True,
    )
    st.plotly_chart(score_radar(scores), use_container_width=True, config={"displayModeBar": False})


# ----------------------------
# Opportunity map
# ----------------------------
st.markdown('<div class="section-title">Market Opportunity Map</div>', unsafe_allow_html=True)
st.plotly_chart(
    market_map(market_map_data()),
    use_container_width=True,
    config={"displayModeBar": False},
)


# ----------------------------
# Portfolio / intelligence
# ----------------------------
p1, p2 = st.columns([1.65, 1])

with p1:
    st.markdown('<div class="section-title">Portfolio Equity Curve</div>', unsafe_allow_html=True)
    curve = demo_portfolio_curve(portfolio_value)
    st.plotly_chart(portfolio_chart(curve), use_container_width=True, config={"displayModeBar": False})

with p2:
    st.markdown('<div class="section-title">AI-Style Research Brief</div>', unsafe_allow_html=True)

    bullet_html = "".join(f"<li style='margin-bottom:9px;'>{x}</li>" for x in analysis_points)

    thesis = (
        f"The model currently ranks {ticker} at {scores['overall']:.1f}/100. "
        f"The strongest factor is "
        f"{max(['quality','valuation','momentum','risk'], key=lambda k: scores[k])}, "
        f"while the weakest factor is "
        f"{min(['quality','valuation','momentum','risk'], key=lambda k: scores[k])}."
    )

    invalidation = (
        f"Reassess the thesis if the score materially deteriorates, price loses major trend support, "
        f"fundamental growth weakens, or the position would exceed your {max_position}% allocation rule."
    )

    st.markdown(
        f"""
        <div class="neon-card">
            <div class="kpi-label">Research Thesis</div>
            <div style="font-size:0.92rem;line-height:1.55;">{thesis}</div>
            <br>
            <div class="kpi-label">Evidence</div>
            <ul style="padding-left:20px;font-size:0.88rem;line-height:1.45;">
                {bullet_html}
            </ul>
            <br>
            <div class="kpi-label">Thesis Invalidation</div>
            <div class="small-muted" style="line-height:1.5;">{invalidation}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ----------------------------
# Watchlist / company data
# ----------------------------
w1, w2 = st.columns([1.55, 1])

with w1:
    st.markdown('<div class="section-title">Stock Ranking / Watchlist</div>', unsafe_allow_html=True)
    watch = demo_watchlist()
    st.dataframe(
        watch,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Score": st.column_config.ProgressColumn(
                "Score",
                min_value=0,
                max_value=100,
                format="%d",
            ),
            "Quality": st.column_config.ProgressColumn(
                "Quality",
                min_value=0,
                max_value=100,
                format="%d",
            ),
            "Momentum": st.column_config.ProgressColumn(
                "Momentum",
                min_value=0,
                max_value=100,
                format="%d",
            ),
            "Risk": st.column_config.ProgressColumn(
                "Risk",
                min_value=0,
                max_value=100,
                format="%d",
            ),
        },
    )

with w2:
    st.markdown('<div class="section-title">Company / Valuation Data</div>', unsafe_allow_html=True)

    pe = info.get("trailingPE")
    pb = info.get("priceToBook")
    roe = info.get("returnOnEquity")
    margin = info.get("profitMargins")
    growth = info.get("revenueGrowth")
    beta = info.get("beta")

    company_rows = [
        ("Sector", str(info.get("sector") or "N/A")),
        ("Industry", str(info.get("industry") or "N/A")),
        ("P/E", f"{pe:.1f}" if isinstance(pe, (int, float)) else "N/A"),
        ("Price / Book", f"{pb:.1f}" if isinstance(pb, (int, float)) else "N/A"),
        ("ROE", f"{roe*100:.1f}%" if isinstance(roe, (int, float)) else "N/A"),
        ("Profit margin", f"{margin*100:.1f}%" if isinstance(margin, (int, float)) else "N/A"),
        ("Revenue growth", f"{growth*100:.1f}%" if isinstance(growth, (int, float)) else "N/A"),
        ("Beta", f"{beta:.2f}" if isinstance(beta, (int, float)) else "N/A"),
    ]

    st.markdown(
        f'<div class="neon-card">{metric_rows(company_rows)}</div>',
        unsafe_allow_html=True,
    )


# ----------------------------
# Execution / research log
# ----------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="section-title">Research Execution Log</div>', unsafe_allow_html=True)

log = pd.DataFrame(
    [
        [snapshot["updated"], ticker, "PRICE", f'{snapshot["price"]:.2f}', snapshot["source"]],
        [snapshot["updated"], ticker, "SCORE", f'{scores["overall"]:.1f}/100', scores["action"]],
        [snapshot["updated"], ticker, "RISK", f'{scores["risk"]:.1f}/100', f'Max DD {metrics["max_drawdown"]*100:.1f}%'],
        [snapshot["updated"], ticker, "TREND", f'RSI {metrics["rsi"]:.1f}', f'3M {metrics["return_3m"]*100:+.1f}%'],
    ],
    columns=["Time", "Ticker", "Module", "Output", "Detail"],
)

st.dataframe(log, use_container_width=True, hide_index=True)

st.markdown(
    """
    <div class="disclaimer">
    Educational / research dashboard only. BUY / HOLD / SELL labels are simplified model outputs, not financial
    advice or automatic trade instructions. Market/fundamental data may be delayed, incomplete or inaccurate.
    Stocks can be highly volatile, past performance does not predict future returns, and invested capital can be lost.
    </div>
    """,
    unsafe_allow_html=True,
)
