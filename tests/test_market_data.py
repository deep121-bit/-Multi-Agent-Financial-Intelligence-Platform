from financial_platform.market_data import MarketDataProvider


def test_market_data_provider_returns_profile_metrics():
    provider = MarketDataProvider()
    profile = provider.get_company_profile("AAPL")

    assert profile["ticker"] == "AAPL"
    assert profile["company_name"]
    assert profile["price"] > 0
    assert profile["market_cap"] > 0
    assert profile["sector"]
