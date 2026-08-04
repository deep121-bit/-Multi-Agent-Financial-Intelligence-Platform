from __future__ import annotations

from typing import Dict, List


class PortfolioManager:
    def __init__(self, storage: Dict[str, object] | None = None) -> None:
        self.storage = storage if storage is not None else {}

    def save_portfolio(self, name: str, tickers: List[str]) -> Dict[str, object]:
        self.storage[name] = tickers
        return {"name": name, "tickers": tickers}

    def get_portfolios(self) -> Dict[str, List[str]]:
        return self.storage
