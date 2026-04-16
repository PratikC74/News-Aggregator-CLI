import json
import sqlite3

def save_json(news, filename="data/news.json"):
    with open(filename, "w") as f:
        json.dump(news, f, indent=4)

def save_sqlite(news):
    conn = sqlite3.connect("data/news.db")
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS news(
            title TEXT,
            source TEXT,
            date TEXT,
            url TEXT
        )
    ''')

    for n in news:
        c.execute("INSERT INTO news VALUES (?, ?, ?, ?)",
                  (n["title"], n["source"], n["date"], n["url"]))

    conn.commit()
    conn.close()