from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class AgentInsight:
    name: str
    note: str


class MultiAgentFinancialIntelligencePlatform:
    def __init__(self) -> None:
        self.agents = [
            "market",
            "sentiment",
            "risk",
        ]

    def run_analysis(
        self,
        *,
        ticker: str,
        price: float,
        price_change_pct: float,
        sentiment_score: float,
        volatility: float,
        portfolio_value: float,
        company_name: str | None = None,
        sector: str | None = None,
    ) -> Dict[str, object]:
        market_signal = "bullish" if price_change_pct > 0 else "cautious"
        sentiment_signal = "bullish" if sentiment_score >= 0.5 else "cautious"
        risk_signal = "medium" if volatility <= 0.5 else "high"

        combined_score = (
            (price_change_pct / 100.0) * 0.4
            + (sentiment_score - 0.5) * 0.4
            + (1.0 - volatility) * 0.2
        )
        overall_signal = "bullish" if combined_score > 0.05 else "cautious"

        company_label = company_name or ticker
        sector_label = sector or "general"
        notes = [
            f"market: {company_label} price {price:.2f} with move {price_change_pct:.2f}%",
            f"sentiment: score {sentiment_score:.2f} indicates {'positive' if sentiment_signal == 'bullish' else 'cautious'} outlook",
            f"risk: volatility {volatility:.2f} leads to {risk_signal} risk band for {sector_label}",
        ]

        portfolio_context = f"portfolio ${portfolio_value:,.2f}"
        return {
            "ticker": ticker,
            "company_name": company_label,
            "sector": sector_label,
            "overall_signal": overall_signal,
            "risk_band": risk_signal,
            "agent_notes": " | ".join(notes),
            "portfolio_context": portfolio_context,
            "insights": [
                AgentInsight(name="market", note=notes[0]),
                AgentInsight(name="sentiment", note=notes[1]),
                AgentInsight(name="risk", note=notes[2]),
            ],
        }
