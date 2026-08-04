from __future__ import annotations

from typing import Dict


class ReportGenerator:
    def generate_report(
        self,
        *,
        company_name: str,
        ticker: str,
        overall_signal: str,
        risk_band: str,
        profile: Dict[str, object],
        news_sentiment: float,
    ) -> str:
        price = profile.get("price", 0.0)
        change_pct = profile.get("change_pct", 0.0)
        return (
            f"{company_name} ({ticker}) shows a {overall_signal} outlook with a {risk_band} risk band. "
            f"Current price is ${price:,.2f} and the move is {change_pct:.2f}%. "
            f"Recent news sentiment is {news_sentiment:.2f}."
        )
