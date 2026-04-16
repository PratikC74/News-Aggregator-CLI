# 📰 News Aggregator CLI

A Python-based Command Line Interface (CLI) tool that fetches real-time news from multiple sources, filters and processes the data, and exports it into structured formats like JSON, CSV, Excel, and SQLite.

---

## 🚀 Features

* 🔍 Fetch latest news using API
* 🧹 Clean and normalize data
* 🧠 Filter news by keyword
* 🗂️ Remove duplicate articles
* ⚠️ Filter invalid/broken links
* 💾 Store data in:

  * JSON
  * SQLite database
* 📊 Export to:

  * CSV
  * Excel (.xlsx)
* 🖥️ Clean CLI output (short headlines)

---

## 🛠️ Tech Stack

* Python
* Requests (API handling)
* Pandas (data processing)
* OpenPyXL (Excel export)
* SQLite3 (database storage)
* Argparse (CLI interface)

---

## 📁 Project Structure

```
News-Aggregator-CLI/
│── main.py
│── fetch_news.py
│── filter_news.py
│── storage.py
│── export.py
│── config.py
│── data/
│── README.md
```

---

## ⚙️ Installation

1. Clone the repository:

```
git clone https://github.com/your-username/News-Aggregator-CLI.git
cd News-Aggregator-CLI
```

2. Install dependencies:

```
pip install requests pandas openpyxl
```

---

## 🔑 Setup API Key

Get your API key from NewsAPI and add it in `config.py`:

```
API_KEY = "your_api_key_here"
```

---

## ▶️ Usage

Run the program using:

```
python main.py
```

### 🔍 With keyword filter

```
python main.py -k "AI"
```

### 📊 Export to Excel

```
python main.py -k "AI" -e excel
```

### 📄 Export to CSV

```
python main.py -k "technology" -e csv
```

---

## 🖥️ Sample Output

```
📰 Top Headlines:

1. NVIDIA GeForce Now launching in India (Android Central)
2. Google Pay feature automates bill payments (Android Central)
3. India approves electronics projects (Yahoo)
4. Samsung update rolls out (Android Central)
5. AI changing healthcare sector (BBC News)

✅ Total articles: 42
```

---

## 📌 Future Improvements

* 🌐 Multiple API support
* 📅 Filter by date
* 🎨 Colored CLI output
* 📊 Dashboard / Web UI
* 🔔 Notifications

---

## 💼 Use Case

This project demonstrates:

* API integration
* Data cleaning and processing
* CLI tool development
* File handling & export automation

---

## 👨‍💻 Author

**Pratik Chidrawar**

---

## ⭐ Contribute

Feel free to fork this repo, raise issues, or submit pull requests.

---

## 📜 License

This project is open-source and available under the MIT License.
