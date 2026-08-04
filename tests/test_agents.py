from financial_platform.agents import MultiAgentFinancialIntelligencePlatform


def test_platform_reports_bullish_signal_for_strong_market_data():
    platform = MultiAgentFinancialIntelligencePlatform()
    report = platform.run_analysis(
        ticker="AAPL",
        price=195.0,
        price_change_pct=1.4,
        sentiment_score=0.78,
        volatility=0.28,
        portfolio_value=50000.0,
    )

    assert report["overall_signal"] == "bullish"
    assert report["risk_band"] == "medium"
    assert "sentiment" in report["agent_notes"]


def test_platform_reports_cautious_signal_for_negative_market_data():
    platform = MultiAgentFinancialIntelligencePlatform()
    report = platform.run_analysis(
        ticker="TSLA",
        price=210.0,
        price_change_pct=-2.1,
        sentiment_score=0.22,
        volatility=0.72,
        portfolio_value=50000.0,
    )

    assert report["overall_signal"] == "cautious"
    assert report["risk_band"] == "high"
    assert "risk" in report["agent_notes"]


def test_platform_accepts_generic_company_name_and_sector():
    platform = MultiAgentFinancialIntelligencePlatform()
    report = platform.run_analysis(
        ticker="MSFT",
        company_name="Microsoft Corporation",
        sector="Technology",
        price=420.0,
        price_change_pct=0.9,
        sentiment_score=0.64,
        volatility=0.32,
        portfolio_value=75000.0,
    )

    assert report["company_name"] == "Microsoft Corporation"
    assert report["sector"] == "Technology"
    assert "Technology" in report["agent_notes"]
