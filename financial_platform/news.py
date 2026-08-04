from __future__ import annotations

from typing import Dict, List


class NewsSentimentService:
    def __init__(self) -> None:
        self._news = {
            "AAPL": [
                {"headline": "Apple expands services ecosystem", "sentiment": 0.78},
                {"headline": "Analysts remain constructive on iPhone demand", "sentiment": 0.72},
            ],
            "MSFT": [
                {"headline": "Microsoft cloud momentum continues", "sentiment": 0.74},
                {"headline": "Enterprise demand supports guidance", "sentiment": 0.69},
            ],
            "TSLA": [
                {"headline": "Tesla production outlook remains volatile", "sentiment": 0.31},
                {"headline": "Investor focus shifts to margins", "sentiment": 0.28},
            ],
            "NVDA": [
                {"headline": "AI demand lifts semiconductor optimism", "sentiment": 0.83},
                {"headline": "Chipmaker sees strong backlog growth", "sentiment": 0.79},
            ],
        }

    def get_news(self, ticker: str) -> List[Dict[str, object]]:
        symbol = ticker.upper()
        return self._news.get(symbol, [{"headline": f"No recent coverage for {symbol}", "sentiment": 0.5}])

    def get_overall_sentiment(self, ticker: str) -> float:
        items = self.get_news(ticker)
        return sum(item["sentiment"] for item in items) / len(items)
