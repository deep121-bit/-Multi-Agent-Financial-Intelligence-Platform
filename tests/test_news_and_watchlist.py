from financial_platform.news import NewsSentimentService


def test_news_service_returns_sentiment_summary():
    service = NewsSentimentService()
    news = service.get_news("AAPL")
    score = service.get_overall_sentiment("AAPL")

    assert news
    assert score > 0
