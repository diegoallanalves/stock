from __future__ import annotations

import streamlit as st


def load_css(path: str = "assets/style.css") -> None:
    with open(path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def kpi_card(label: str, value: str, sub: str = "", accent: str = "") -> None:
    cls = f"neon-card {accent}".strip()
    st.markdown(
        f"""
        <div class="{cls}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_rows(rows: list[tuple[str, str]]) -> str:
    html = ""
    for name, value in rows:
        html += (
            '<div class="metric-row">'
            f'<span class="metric-name">{name}</span>'
            f'<span class="metric-value">{value}</span>'
            "</div>"
        )
    return html


def research_signal_box(scores: dict, metrics: dict) -> None:
    tone = scores["tone"]
    tone_class = {
        "positive": "positive",
        "negative": "negative",
        "amber": "amber",
    }.get(tone, "pink")

    st.markdown(
        f"""
        <div class="signal-box">
            <div class="kpi-label">Research Signal</div>
            <div class="signal-main {tone_class}">{scores["action"]}</div>
            <div style="margin-top:14px;font-size:1.15rem;">
                Investment Score <b class="pink">{scores["overall"]:.1f}/100</b>
            </div>
            <div class="small-muted" style="margin-top:8px;">
                RSI {metrics["rsi"]:.1f} · Volatility {metrics["volatility"]*100:.1f}% · Max DD {metrics["max_drawdown"]*100:.1f}%
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
