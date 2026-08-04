from financial_platform.portfolio import PortfolioManager
from financial_platform.reporting import ReportGenerator


def test_portfolio_manager_saves_and_lists_portfolios():
    manager = PortfolioManager(storage={})
    portfolio = manager.save_portfolio("Growth", ["AAPL", "MSFT", "NVDA"])

    assert portfolio["name"] == "Growth"
    assert manager.get_portfolios()["Growth"] == ["AAPL", "MSFT", "NVDA"]


def test_report_generator_creates_summary_text():
    generator = ReportGenerator()
    report = generator.generate_report(
        company_name="Apple Inc.",
        ticker="AAPL",
        overall_signal="bullish",
        risk_band="medium",
        profile={"price": 195.0, "change_pct": 1.4},
        news_sentiment=0.75,
    )

    assert "Apple Inc." in report
    assert "bullish" in report
    assert "medium" in report
