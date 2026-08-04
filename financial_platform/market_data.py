from __future__ import annotations

import json
import os
import urllib.request
from typing import Dict, Optional


class MarketDataProvider:
    def __init__(self) -> None:
        self._profiles = {
            "AAPL": {"company_name": "Apple Inc.", "sector": "Technology", "price": 195.0, "change_pct": 1.4, "market_cap": 3.0e12, "volume": 52000000},
            "MSFT": {"company_name": "Microsoft Corporation", "sector": "Technology", "price": 420.0, "change_pct": 0.9, "market_cap": 3.1e12, "volume": 27000000},
            "TSLA": {"company_name": "Tesla, Inc.", "sector": "Automotive", "price": 210.0, "change_pct": -2.1, "market_cap": 6.7e11, "volume": 98000000},
            "JPM": {"company_name": "JPMorgan Chase", "sector": "Financial Services", "price": 210.0, "change_pct": 0.5, "market_cap": 6.2e11, "volume": 13000000},
            "NVDA": {"company_name": "NVIDIA Corporation", "sector": "Semiconductors", "price": 124.0, "change_pct": 2.3, "market_cap": 3.0e12, "volume": 66000000},
            "AMZN": {"company_name": "Amazon.com", "sector": "E-commerce", "price": 180.0, "change_pct": 0.7, "market_cap": 1.9e12, "volume": 43000000},
            "GOOGL": {"company_name": "Alphabet Inc.", "sector": "Technology", "price": 172.0, "change_pct": 1.1, "market_cap": 2.1e12, "volume": 31000000},
            "META": {"company_name": "Meta Platforms", "sector": "Technology", "price": 485.0, "change_pct": 1.8, "market_cap": 1.2e12, "volume": 12000000},
            "BAC": {"company_name": "Bank of America", "sector": "Financial Services", "price": 39.0, "change_pct": -0.3, "market_cap": 3.0e11, "volume": 41000000},
        }
        self._api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

    def _fetch_api_profile(self, ticker: str) -> Optional[Dict[str, object]]:
        if not self._api_key:
            return None
        try:
            url = f"https://www.alphavantage.co/query?function=OVERVIEW&symbol={ticker}&apikey={self._api_key}"
            with urllib.request.urlopen(url, timeout=10) as response:
                data = json.load(response)
            if data.get("Symbol"):
                return {
                    "company_name": data.get("Name", ticker),
                    "sector": data.get("Sector", "Unknown"),
                    "price": float(data.get("Price", 0.0) or 0.0),
                    "change_pct": float(data.get("52WeekChange", 0.0) or 0.0),
                    "market_cap": float(data.get("MarketCapitalization", 0.0) or 0.0),
                    "volume": int(data.get("DividendYield", 0) or 0),
                }
        except Exception:
            return None
        return None

    def get_company_profile(self, ticker: str) -> Dict[str, object]:
        symbol = ticker.upper()
        api_profile = self._fetch_api_profile(symbol)
        if api_profile is not None:
            return {"ticker": symbol, **api_profile}

        profile = self._profiles.get(symbol)
        if profile is None:
            profile = {
                "company_name": symbol,
                "sector": "Unknown",
                "price": 100.0,
                "change_pct": 0.0,
                "market_cap": 0.0,
                "volume": 0,
            }
        return {"ticker": symbol, **profile}
