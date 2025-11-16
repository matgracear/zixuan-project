# news_fetcher.py
import requests
import os
from dotenv import load_dotenv

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")


def get_sample_news(topic="general"):
    """
    Returns fallback headlines if NewsAPI fails.
    """
    sample_headlines = {
        "technology": [
            "1. New AI chip boosts processing speed - TechCrunch",
            "2. Major cybersecurity breach hits popular app - The Verge",
            "3. Electric cars reach record sales this year - Engadget"
        ],
        "sports": [
            "1. Thunder could be better than last season's champions - Sports Illustrated",
            "2. Notre Dame-Pitt Week 12 picks - 247Sports",
            "3. College football rankings update - ESPN"
        ],
        "health": [
            "1. New vaccine shows promising results - Medical News Today",
            "2. Tips for a healthier lifestyle in 2025 - WebMD",
            "3. Mental health awareness campaign launched - CNN Health"
        ]
    }

    return "\n".join(sample_headlines.get(topic.lower(), [
        "1. Breaking news: Major event happening today",
        "2. Global markets experience sudden changes",
        "3. Interesting developments in science and technology"
    ]))


def get_latest_news(query="technology"):
    """
    Fetches the latest news for a given topic from NewsAPI.
    Falls back to sample headlines if NewsAPI fails or returns no articles.
    """
    if not NEWS_API_KEY:
        return get_sample_news(query)

    url = f"https://newsapi.org/v2/everything?q={query}&language=en&apiKey={NEWS_API_KEY}"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if data.get("status") != "ok" or not data.get("articles"):
            return get_sample_news(query)

        articles = data["articles"][:5]  # take top 5
        headlines = [f"{i+1}. {article['title']}" for i, article in enumerate(articles)]
        return "\n".join(headlines)

    except Exception:
        return get_sample_news(query)



