def filter_news(news, keyword=None):
    if keyword:
        news = [n for n in news if keyword.lower() in n["title"].lower()]
    
    # Remove duplicates
    seen = set()
    unique_news = []

    for n in news:
        if n["title"] not in seen:
            unique_news.append(n)
            seen.add(n["title"])

    return unique_news