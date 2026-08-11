# 📈 Stock Intelligence Dashboard

A dark/neon **stock research and quantitative analytics dashboard** built with **Python, Streamlit, Pandas, Plotly and Yahoo Finance data**.

The project turns market prices, technical indicators, company fundamentals and risk metrics into an interactive research interface designed to make stock analysis easier to understand.

> ⚠️ **Disclaimer:** This project is an educational and research tool. BUY / HOLD / SELL signals and research classifications are experimental model outputs, not personalised financial advice or automated trading instructions. Stocks can be highly volatile and invested capital can be lost.

---

## 🖥️ Dashboard Preview

![Stock Intelligence Dashboard](docs/images/dashboard-overview.png)

### Market Opportunity Map

![Market Opportunity Map](docs/images/market-opportunity-map.png)

### Research, Ranking & Company Data

![Research Ranking](docs/images/research-ranking.png)

---

## ✨ Key Features

- 📡 Stock lookup through Yahoo Finance (`yfinance`)
- 🛟 Automatic demo-data fallback if live/current market data is unavailable
- 🕯️ Interactive candlestick chart
- 📊 Trading volume visualization
- 📈 SMA 20 and SMA 50 moving averages
- ⚡ RSI (Relative Strength Index)
- 🧮 Multi-factor quantitative scoring
- 🏢 Quality score
- 💰 Valuation score
- 🚀 Momentum score
- 🛡️ Observed-risk score
- 🎯 Overall investment-research score
- 🤖 BUY / HOLD / SELL research signal bot
- 👀 WATCH / CONSIDER / AVOID-style research classification
- 📉 Volatility and maximum-drawdown analysis
- 💼 Portfolio allocation / position-cap controls
- 🗺️ Market opportunity map
- 🏆 Stock research ranking
- 🧠 Explainable research brief
- 🧾 Investment thesis and thesis-invalidation panel
- 🖥️ Dark neon trading-terminal interface

---

## 🧠 How the Research Model Works

The dashboard does **not** attempt to guarantee which stock will rise next.

Instead, it combines several independent dimensions:

| Factor | What it tries to measure |
|---|---|
| **Quality** | Profitability and selected company fundamentals |
| **Valuation** | How expensive or inexpensive the stock appears under the model |
| **Momentum** | Strength of recent price behaviour |
| **Risk** | Observed volatility, drawdown and related risk characteristics |
| **Overall Score** | Weighted combination of the research factors |

The **Signal Bot** applies additional trend and risk conditions to classify the current setup as a research-oriented **BUY**, **HOLD / WATCH**, or **SELL / REDUCE** signal.

These signals should be interpreted as prompts for **further research**, not as instructions to place a trade.

---

## 📊 Indicators

### SMA 20 / SMA 50

**SMA** means *Simple Moving Average*.

The dashboard calculates 20-period and 50-period moving averages to help visualize the direction of the recent trend.

### RSI

**RSI** means *Relative Strength Index*.

It is a momentum indicator ranging from 0 to 100. It can help identify when price momentum is unusually strong or weak, but it should not be used alone as a buy/sell rule.

### Maximum Drawdown

Maximum drawdown measures the largest decline from a previous peak during the analysed period.

### Volatility

Volatility measures how strongly the stock price has fluctuated. Higher volatility generally means larger potential price movements in either direction.

---

## 💼 Portfolio Risk Controls

The sidebar allows the user to enter:

- **Portfolio value**
- **Maximum single-stock allocation**

For example:

```text
Portfolio value: 10,000
Maximum allocation: 8%
Position cap: 800
```

The position cap is a **risk-control calculation**, not a recommendation to invest that amount.

---

## 🌎 Example Tickers

### United States

```text
AAPL
MSFT
NVDA
AMZN
GOOGL
META
JPM
```

### Brazil / B3

Yahoo Finance normally uses the `.SA` suffix for Brazilian stocks:

```text
PETR4.SA
VALE3.SA
ITUB4.SA
WEGE3.SA
BBDC4.SA
BBAS3.SA
```

---

## 🛠️ Technology Stack

- **Python**
- **Streamlit**
- **Pandas**
- **NumPy**
- **Plotly**
- **yfinance / Yahoo Finance**
- **HTML / CSS** for custom Streamlit styling

---

## 📁 Project Structure

```text
stock_intelligence_dashboard/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   └── style.css
│
├── components/
│   ├── __init__.py
│   ├── charts.py
│   └── ui.py
│
├── services/
│   ├── __init__.py
│   ├── market_data.py
│   ├── indicators.py
│   ├── scoring.py
│   └── portfolio.py
│
└── docs/
    └── images/
        ├── dashboard-overview.png
        ├── market-opportunity-map.png
        └── research-ranking.png
```

---

## 🚀 Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/diegoallanalves/stock.git
cd stock
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python -m venv myenv
source myenv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Streamlit

```bash
streamlit run app.py
```

Streamlit normally opens the application automatically.

If necessary, open:

```text
http://localhost:8501
```

---

## 🔎 Beginner Workflow

A simple way to use the dashboard is:

1. Enter a **ticker**.
2. Select the historical period.
3. Check the **Investment Score**.
4. Read the **Quality, Valuation, Momentum and Risk** factors.
5. Inspect the candlestick chart and moving averages.
6. Check **RSI, volatility and maximum drawdown**.
7. Read the research brief to understand *why* the model produced its score.
8. Use the position cap as a portfolio-risk reference.
9. Perform additional company and market research before making any investment decision.

---

## 🧪 Current Project Status

This is a portfolio / research project under active development.

The current scoring and signal algorithms are **experimental quantitative heuristics**. They have not yet been validated sufficiently to be treated as a production investment strategy.

### Planned Improvements

- [ ] Historical backtesting engine
- [ ] Signal-performance validation
- [ ] Benchmark comparison (e.g. market index)
- [ ] Improved factor normalization
- [ ] Additional fundamental indicators
- [ ] Configurable scoring weights
- [ ] Expanded stock screener
- [ ] Watchlist persistence
- [ ] Portfolio tracking
- [ ] News and sentiment analysis
- [ ] Model explainability improvements
- [ ] Deployment as a public Streamlit application

---

## 🎯 Project Purpose

This project was developed as part of a **Data / Python / AI portfolio** to demonstrate practical skills in:

- Data ingestion
- Data transformation
- Financial analytics
- Feature engineering
- Quantitative scoring
- Risk analysis
- Interactive visualization
- Explainable decision-support systems
- Python application development
- Streamlit UI/UX design

---

## ⚠️ Important Disclaimer

This software is provided for **educational, demonstration and research purposes only**.

The information, scores, classifications and signals produced by the application:

- are not personalised financial advice;
- are not recommendations to buy, sell or hold securities;
- may rely on delayed, incomplete or inaccurate market/fundamental data;
- do not guarantee future performance;
- should not be used as the sole basis for an investment decision.

Investing involves risk, including the possible loss of capital.

---

## 👨‍💻 Author

**Diego Alves**

If you find the project interesting, feel free to explore the repository and connect with me on GitHub.

---

⭐ If you like the project, consider giving the repository a star.
