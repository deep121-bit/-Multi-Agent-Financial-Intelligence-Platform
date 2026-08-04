# Architecture Overview

```text
User Browser
   |
   v
Streamlit Dashboard (app.py)
   |
   +--> Analysis Engine (financial_platform/agents.py)
   |
   +--> Market Data Provider (financial_platform/market_data.py)
   |
   +--> News Sentiment Service (financial_platform/news.py)
   |
   +--> Portfolio Manager (financial_platform/portfolio.py)
   |
   +--> Report Generator (financial_platform/reporting.py)
   |
   +--> Test Suite (tests/)
```

## Description
- The Streamlit app serves as the main user interface.
- The analysis engine calculates signals.
- Market and news services enrich the analysis.
- Portfolio and reporting modules provide watchlist, alert, and report capabilities.
