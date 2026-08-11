from __future__ import annotations

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd


PINK = "#ff2bb5"
GREEN = "#00e59b"
RED = "#ff4d6d"
CYAN = "#46f7d7"
PURPLE = "#9d4edd"
GRID = "rgba(255,255,255,0.05)"
TEXT = "#ffffff"
BG = "#050507"


def _base_layout(fig, height: int = 390):
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=30, b=10),
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(color=TEXT, size=11),
        hovermode="x unified",
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0,
            bgcolor="rgba(0,0,0,0)",
        ),
        xaxis=dict(gridcolor=GRID, zeroline=False),
        yaxis=dict(gridcolor=GRID, zeroline=False),
    )
    return fig


def price_chart(df: pd.DataFrame, ticker: str):
    fig = make_subplots(
        rows=2,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.78, 0.22],
    )

    fig.add_trace(
        go.Candlestick(
            x=df.index,
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name=ticker,
            increasing_line_color=GREEN,
            decreasing_line_color=RED,
            increasing_fillcolor=GREEN,
            decreasing_fillcolor=RED,
        ),
        row=1,
        col=1,
    )

    if "SMA20" in df:
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df["SMA20"],
                name="SMA 20",
                mode="lines",
                line=dict(color=CYAN, width=1.25),
            ),
            row=1,
            col=1,
        )

    if "SMA50" in df:
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df["SMA50"],
                name="SMA 50",
                mode="lines",
                line=dict(color=PINK, width=1.3),
            ),
            row=1,
            col=1,
        )

    colors = [GREEN if c >= o else RED for o, c in zip(df["Open"], df["Close"])]
    fig.add_trace(
        go.Bar(
            x=df.index,
            y=df["Volume"],
            marker_color=colors,
            name="Volume",
            opacity=0.55,
        ),
        row=2,
        col=1,
    )

    fig.update_layout(
        height=500,
        margin=dict(l=8, r=8, t=35, b=5),
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(color=TEXT, size=11),
        xaxis_rangeslider_visible=False,
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0,
            bgcolor="rgba(0,0,0,0)",
        ),
    )

    fig.update_xaxes(gridcolor=GRID, zeroline=False)
    fig.update_yaxes(gridcolor=GRID, zeroline=False)
    return fig


def score_radar(scores: dict):
    labels = ["Quality", "Valuation", "Momentum", "Risk", "Overall"]
    values = [
        scores["quality"],
        scores["valuation"],
        scores["momentum"],
        scores["risk"],
        scores["overall"],
    ]
    values += [values[0]]
    labels += [labels[0]]

    fig = go.Figure(
        go.Scatterpolar(
            r=values,
            theta=labels,
            fill="toself",
            line=dict(color=PINK, width=2),
            fillcolor="rgba(255,43,181,0.14)",
        )
    )
    fig.update_layout(
        height=330,
        margin=dict(l=20, r=20, t=35, b=25),
        paper_bgcolor=BG,
        font=dict(color=TEXT),
        polar=dict(
            bgcolor=BG,
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                gridcolor=GRID,
                tickfont=dict(size=9),
            ),
            angularaxis=dict(gridcolor=GRID),
        ),
        showlegend=False,
    )
    return fig


def portfolio_chart(df: pd.DataFrame):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Portfolio"],
            mode="lines",
            name="Portfolio",
            line=dict(color=GREEN, width=2.2),
            fill="tozeroy",
            fillcolor="rgba(0,229,155,0.06)",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Benchmark"],
            mode="lines",
            name="Benchmark",
            line=dict(color=PINK, width=1.4),
        )
    )
    return _base_layout(fig, 310)


def market_map(df: pd.DataFrame):
    fig = px.scatter(
        df,
        x="Momentum",
        y="Risk",
        size="Size",
        color="Score",
        text="Ticker",
        hover_name="Ticker",
        hover_data={"Score": True, "Momentum": True, "Risk": True, "Size": False},
        color_continuous_scale=["#7d173f", "#5b2c83", "#ff2bb5", "#00e59b"],
        range_x=[30, 100],
        range_y=[35, 100],
        size_max=28,
    )

    fig.update_traces(
        textposition="top center",
        marker=dict(line=dict(width=1, color="rgba(255,255,255,0.18)")),
    )

    fig.update_layout(
        height=420,
        margin=dict(l=10, r=10, t=20, b=10),
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(color=TEXT, size=10),
        coloraxis_showscale=False,
        xaxis_title="Momentum →",
        yaxis_title="Lower observed risk →",
        xaxis=dict(gridcolor=GRID),
        yaxis=dict(gridcolor=GRID),
    )

    fig.add_vline(x=60, line_dash="dot", line_color="rgba(255,255,255,0.12)")
    fig.add_hline(y=60, line_dash="dot", line_color="rgba(255,255,255,0.12)")
    return fig


def gauge(score: float):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={"suffix": "/100", "font": {"size": 30}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#777"},
                "bar": {"color": PINK},
                "bgcolor": "#111015",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 45], "color": "rgba(255,77,109,0.12)"},
                    {"range": [45, 70], "color": "rgba(255,189,89,0.10)"},
                    {"range": [70, 100], "color": "rgba(0,229,155,0.10)"},
                ],
            },
        )
    )
    fig.update_layout(
        height=230,
        margin=dict(l=25, r=25, t=25, b=10),
        paper_bgcolor=BG,
        font=dict(color=TEXT),
    )
    return fig
