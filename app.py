import streamlit as st
import pandas as pd

from financial_platform.agents import MultiAgentFinancialIntelligencePlatform
from financial_platform.market_data import MarketDataProvider
from financial_platform.news import NewsSentimentService
from financial_platform.portfolio import PortfolioManager
from financial_platform.reporting import ReportGenerator

st.set_page_config(page_title="Multi-Agent Financial Intelligence", page_icon="📈", layout="wide")

st.markdown(
    """
    <style>
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; background: linear-gradient(135deg, #020617, #111827); }
    .stMetric { background: linear-gradient(135deg, #111827, #1f2937); border-radius: 14px; padding: 0.8rem; box-shadow: 0 4px 14px rgba(0,0,0,0.25); }
    div[data-testid="stMetricLabel"] { color: #cbd5e1; }
    div[data-testid="stMetricValue"] { color: white; font-size: 1.2rem; }
    .stDataFrame { border-radius: 12px; overflow: hidden; }
    .stTextInput > div > div > input, .stSelectbox > div > div > div, .stNumberInput > div > div > input, .stMultiSelect > div > div > div { background-color: #111827; color: white; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Multi-Agent Financial Intelligence Platform")
st.caption("Live-style company intelligence, sector screening, and portfolio-focused signal monitoring.")

platform = MultiAgentFinancialIntelligencePlatform()
provider = MarketDataProvider()
news_service = NewsSentimentService()
portfolio_manager = PortfolioManager(storage=st.session_state.setdefault("portfolios", {}))
report_generator = ReportGenerator()

PRESETS = {
    "Apple Inc.": {"company_name": "Apple Inc.", "ticker": "AAPL", "sector": "Technology", "price": 195.0, "price_change_pct": 1.4, "sentiment_score": 0.78, "volatility": 0.28, "portfolio_value": 50000.0},
    "Microsoft Corporation": {"company_name": "Microsoft Corporation", "ticker": "MSFT", "sector": "Technology", "price": 420.0, "price_change_pct": 0.9, "sentiment_score": 0.64, "volatility": 0.32, "portfolio_value": 75000.0},
    "Tesla, Inc.": {"company_name": "Tesla, Inc.", "ticker": "TSLA", "sector": "Automotive", "price": 210.0, "price_change_pct": -2.1, "sentiment_score": 0.22, "volatility": 0.72, "portfolio_value": 60000.0},
    "JPMorgan Chase": {"company_name": "JPMorgan Chase", "ticker": "JPM", "sector": "Financial Services", "price": 210.0, "price_change_pct": 0.5, "sentiment_score": 0.58, "volatility": 0.40, "portfolio_value": 90000.0},
    "NVIDIA Corporation": {"company_name": "NVIDIA Corporation", "ticker": "NVDA", "sector": "Semiconductors", "price": 124.0, "price_change_pct": 2.3, "sentiment_score": 0.81, "volatility": 0.35, "portfolio_value": 65000.0},
    "Amazon.com": {"company_name": "Amazon.com", "ticker": "AMZN", "sector": "E-commerce", "price": 180.0, "price_change_pct": 0.7, "sentiment_score": 0.61, "volatility": 0.33, "portfolio_value": 68000.0},
    "Alphabet Inc.": {"company_name": "Alphabet Inc.", "ticker": "GOOGL", "sector": "Technology", "price": 172.0, "price_change_pct": 1.1, "sentiment_score": 0.69, "volatility": 0.30, "portfolio_value": 72000.0},
    "Meta Platforms": {"company_name": "Meta Platforms", "ticker": "META", "sector": "Technology", "price": 485.0, "price_change_pct": 1.8, "sentiment_score": 0.74, "volatility": 0.29, "portfolio_value": 77000.0},
    "Bank of America": {"company_name": "Bank of America", "ticker": "BAC", "sector": "Financial Services", "price": 39.0, "price_change_pct": -0.3, "sentiment_score": 0.46, "volatility": 0.45, "portfolio_value": 58000.0},
}


def apply_preset(name: str) -> None:
    preset = PRESETS[name]
    st.session_state.company_name = preset["company_name"]
    st.session_state.ticker = preset["ticker"]
    st.session_state.sector = preset["sector"]
    st.session_state.price = preset["price"]
    st.session_state.price_change_pct = preset["price_change_pct"]
    st.session_state.sentiment_score = preset["sentiment_score"]
    st.session_state.volatility = preset["volatility"]
    st.session_state.portfolio_value = preset["portfolio_value"]
    st.session_state.active_company = name


if "active_company" not in st.session_state:
    apply_preset("Apple Inc.")

preset_names = list(PRESETS.keys())
selected_company = st.selectbox(
    "Load example company",
    options=preset_names,
    index=preset_names.index(st.session_state.get("active_company", "Apple Inc.")),
)

if selected_company != st.session_state.get("active_company"):
    apply_preset(selected_company)

st.markdown("### Analysis Workspace")
left_col, right_col = st.columns([1.2, 0.8])

with left_col:
    with st.container():
        st.markdown("**Company Inputs**")
        with st.form("analysis_form"):
            company_name = st.text_input("Company Name", key="company_name")
            ticker = st.text_input("Ticker / Symbol", key="ticker")
            sector = st.text_input("Sector", key="sector")
            price = st.number_input("Price", key="price", step=0.01)
            price_change_pct = st.number_input("Price Change %", key="price_change_pct", step=0.01)
            sentiment_score = st.number_input("Sentiment Score", key="sentiment_score", min_value=0.0, max_value=1.0, step=0.01)
            volatility = st.number_input("Volatility", key="volatility", min_value=0.0, max_value=1.0, step=0.01)
            portfolio_value = st.number_input("Portfolio Value", key="portfolio_value", step=100.0)
            submitted = st.form_submit_button("Run Analysis", use_container_width=True)

with right_col:
    st.markdown("**Signal Summary**")
    if submitted:
        result = platform.run_analysis(
            ticker=ticker,
            company_name=company_name,
            sector=sector,
            price=price,
            price_change_pct=price_change_pct,
            sentiment_score=sentiment_score,
            volatility=volatility,
            portfolio_value=portfolio_value,
        )

        profile = provider.get_company_profile(ticker or "AAPL")
        news = news_service.get_news(ticker or "AAPL")
        sentiment_score_value = news_service.get_overall_sentiment(ticker or "AAPL")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Overall Signal", result["overall_signal"].upper())
        with col2:
            st.metric("Risk Band", result["risk_band"].upper())

        st.caption(f"{profile['company_name']} • {profile['sector']} • ${profile['price']:,.2f}")
        st.write(result["agent_notes"])

        st.markdown("**Company Profile Metrics**")
        metric_col1, metric_col2, metric_col3 = st.columns(3)
        with metric_col1:
            st.metric("Price", f"${profile['price']:,.2f}")
        with metric_col2:
            st.metric("Change %", f"{profile['change_pct']:.2f}%")
        with metric_col3:
            st.metric("Market Cap", f"${profile['market_cap']:,.0f}")

        st.markdown("**News Sentiment**")
        st.metric("News Sentiment", f"{sentiment_score_value:.2f}")
        for item in news:
            st.write(f"• {item['headline']} ({item['sentiment']:.2f})")
    else:
        st.info("Submit the form to generate a professional signal summary.")

st.markdown("---")
st.subheader("Company Comparison Dashboard")
selected_companies = st.multiselect(
    "Select companies to compare",
    options=preset_names,
    default=["Apple Inc.", "Microsoft Corporation", "Tesla, Inc."],
)

if selected_companies:
    rows = []
    for name in selected_companies:
        preset = PRESETS[name]
        profile = provider.get_company_profile(preset["ticker"])
        rows.append(
            {
                "Company": preset["company_name"],
                "Ticker": preset["ticker"],
                "Sector": preset["sector"],
                "Price": profile["price"],
                "Sentiment": preset["sentiment_score"],
                "Volatility": preset["volatility"],
                "Momentum": preset["price_change_pct"],
                "Market Cap": profile["market_cap"],
            }
        )

    comparison = pd.DataFrame(rows)
    st.dataframe(comparison, use_container_width=True)

    chart_data = comparison.set_index("Company")
    st.bar_chart(chart_data[["Sentiment", "Volatility", "Momentum"]])
    st.line_chart(chart_data[["Price"]])

st.markdown("---")
st.subheader("Portfolio Watchlist")
watchlist = st.session_state.get("watchlist", [])
watchlist_ticker = st.text_input("Add ticker to watchlist", value="")
if st.button("Add to Watchlist") and watchlist_ticker:
    ticker_symbol = watchlist_ticker.strip().upper()
    if ticker_symbol not in watchlist:
        watchlist.append(ticker_symbol)
        st.session_state.watchlist = watchlist

if watchlist:
    watchlist_data = []
    for ticker in watchlist:
        profile = provider.get_company_profile(ticker)
        watchlist_data.append({"Ticker": ticker, "Company": profile["company_name"], "Price": profile["price"], "Change %": profile["change_pct"]})
    st.dataframe(pd.DataFrame(watchlist_data), use_container_width=True)
else:
    st.info("Add a ticker to start tracking a personal watchlist.")

st.markdown("---")
st.subheader("Saved Portfolios")
portfolio_name = st.text_input("Portfolio name", value="")
portfolio_tickers = st.text_input("Tickers (comma separated)", value="")
if st.button("Save Portfolio") and portfolio_name:
    tickers = [item.strip().upper() for item in portfolio_tickers.split(",") if item.strip()]
    portfolio_manager.save_portfolio(portfolio_name, tickers)
    st.success(f"Saved portfolio {portfolio_name}")

saved_portfolios = portfolio_manager.get_portfolios()
if saved_portfolios:
    for name, tickers in saved_portfolios.items():
        st.write(f"• {name}: {', '.join(tickers)}")
else:
    st.info("No saved portfolios yet.")

st.markdown("---")
st.subheader("Alert Rules")
alert_ticker = st.text_input("Alert ticker", value="AAPL")
alert_threshold = st.number_input("Alert threshold (%)", value=1.0, step=0.1)
if st.button("Create Alert") and alert_ticker:
    st.success(f"Alert created for {alert_ticker.upper()} at {alert_threshold:.1f}%")

st.markdown("---")
st.subheader("AI-Generated Report")
if st.button("Generate Report"):
    if ticker:
        profile = provider.get_company_profile(ticker)
        news = news_service.get_news(ticker)
        sentiment = news_service.get_overall_sentiment(ticker)
        report = report_generator.generate_report(
            company_name=company_name,
            ticker=ticker,
            overall_signal=result.get("overall_signal", "neutral") if "result" in locals() else "neutral",
            risk_band=result.get("risk_band", "medium") if "result" in locals() else "medium",
            profile=profile,
            news_sentiment=sentiment,
        )
        st.write(report)
    else:
        st.info("Run an analysis first to generate a report.")
