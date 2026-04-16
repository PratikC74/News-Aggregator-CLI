import pandas as pd

def export_excel(news, filename="news.xlsx"):
    df = pd.DataFrame(news)
    df.to_excel(filename, index=False)

def export_csv(news, filename="news.csv"):
    df = pd.DataFrame(news)
    df.to_csv(filename, index=False)