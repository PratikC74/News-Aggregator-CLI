import requests
from config import API_KEY

def fetch_news(query="india"):
    url = f"https://newsapi.org/v2/everything?q={query}&apiKey={API_KEY}"

    response = requests.get(url)
    data = response.json()

    articles = []

    for article in data.get("articles", []):
        articles.append({
            "title": article["title"],
            "source": article["source"]["name"],
            "date": article["publishedAt"],
            "url": article["url"]
        })

    return articles