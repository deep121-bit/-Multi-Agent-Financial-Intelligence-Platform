# Multi-Agent Financial Intelligence Platform

A professional, interactive Streamlit application for company analysis, market signal monitoring, portfolio watchlists, saved portfolios, alert rules, and AI-style reporting.

![Dashboard Preview](landing_page.html)

## Features
- Analyze companies by ticker, company name, and sector
- Generate bullish/cautious signal summaries
- Compare multiple companies visually
- Track a personal watchlist
- Save named portfolios of tickers
- Create simple alert rules
- Generate AI-style summary reports
- Use built-in demo market data or optional Alpha Vantage-style API integration

## Project Structure
- app.py - main Streamlit dashboard
- financial_platform/agents.py - core analysis engine
- financial_platform/market_data.py - market profile data provider
- financial_platform/news.py - simple news sentiment service
- financial_platform/portfolio.py - portfolio persistence helpers
- financial_platform/reporting.py - report generation logic
- tests/ - automated tests

## Installation
```bash
python -m pip install -r requirements.txt
```

## Run locally
```bash
python -m streamlit run app.py
```

If the `streamlit` command is not recognized on Windows, use the module form above. It works reliably with the project environment.

## Optional API setup
Set an environment variable for Alpha Vantage-style integration:
```bash
set ALPHA_VANTAGE_API_KEY=your_api_key
```

## Testing
```bash
python -m pytest -q
```

## Deployment ideas
- Deploy to Streamlit Community Cloud
- Deploy to Railway, Render, or Hugging Face Spaces
- Connect a real financial API for live market data

## Additional project materials
- [github_upload_checklist.md](github_upload_checklist.md)
- [pitch_summary.md](pitch_summary.md)
- [demo_script.md](demo_script.md)
- [deployment_steps.md](deployment_steps.md)
- [architecture_diagram.md](architecture_diagram.md)
- [youtube_demo_script.md](youtube_demo_script.md)
