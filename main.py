import argparse
from fetch_news import fetch_news
from filter_news import filter_news
from storage import save_json, save_sqlite
from export import export_csv, export_excel


#  Display short, clean headlines
def display_news(news):
    print("\n📰 Top Headlines:\n")

    for i, n in enumerate(news[:5], start=1):
        title = n.get("title", "No Title")
        source = n.get("source", "Unknown")

        # Shorten long titles
        if len(title) > 60:
            title = title[:60] + "..."

        print(f"{i}. {title} ({source})")

    print(f"\n✅ Total articles: {len(news)}")


# Remove duplicate news
def remove_duplicates(news):
    seen = set()
    unique_news = []

    for n in news:
        if n["title"] not in seen:
            seen.add(n["title"])
            unique_news.append(n)

    return unique_news


def main():
    parser = argparse.ArgumentParser(description="News Aggregator CLI")

    parser.add_argument("-k", "--keyword", help="Filter by keyword")
    parser.add_argument("-e", "--export", choices=["csv", "excel"], help="Export format")

    args = parser.parse_args()

    print("🚀 Fetching news...\n")

    news = fetch_news()

    #  If no data
    if not news:
        print("No news fetched! Check API key or internet.")
        return

    #  Clean data
    news = remove_duplicates(news)
    news = [n for n in news if "consent.yahoo.com" not in n["url"]]

    # Apply keyword filter
    if args.keyword:
        news = filter_news(news, args.keyword)

    #  Display headlines
    display_news(news)

    #  Save data
    save_json(news)
    save_sqlite(news)

    # Export options
    if args.export == "csv":
        export_csv(news)
    elif args.export == "excel":
        export_excel(news)

    print("\n✅ News aggregated successfully!")


if __name__ == "__main__":
    main()