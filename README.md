# 🕷️ Web Scraper + CSV Export

A Python script that scrapes all quotes, authors, and tags from [quotes.toscrape.com](https://quotes.toscrape.com) — a site built specifically for scraping practice — and exports everything to a CSV file.

---

## Features

- Scrapes all **100 quotes** across **10 pages** automatically
- Handles **pagination** — follows "Next" links until the last page
- Extracts **quote text**, **author**, and **tags** for each entry
- Exports clean data to **CSV** with a single command
- Polite request delay between pages to avoid hammering the server
- Basic **error handling** for network failures

---

## Output Example

The script produces `output.csv` with the following structure:

| quote | author | tags |
|---|---|---|
| The world as we have created it is a process of our thinking... | Albert Einstein | change, deep-thoughts, thinking, world |
| It is our choices, Harry, that show what we truly are... | J.K. Rowling | abilities, choices |
| There are only two ways to live your life... | Albert Einstein | inspirational, life, live, miracle, miracles |

Raw CSV preview (`output.csv`):

```
quote,author,tags
The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.,Albert Einstein,"change, deep-thoughts, thinking, world"
"It is our choices, Harry, that show what we truly are, far more than our abilities.",J.K. Rowling,"abilities, choices"
There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.,Albert Einstein,"inspirational, life, live, miracle, miracles"
"The person, be it gentleman or lady, who has not pleasure in a good novel, must be intolerably stupid.",Jane Austen,"aliteracy, books, classic, humor"
"Imperfection is beauty, madness is genius and it's better to be absolutely ridiculous than absolutely boring.",Marilyn Monroe,"be-yourself, inspirational"
```

---

## Terminal Output

```
2026-06-18 20:19:06 - INFO - Starting scraper for https://quotes.toscrape.com
2026-06-18 20:19:07 - INFO - Found 10 quotes on page 1 (total: 10)
2026-06-18 20:19:08 - INFO - Found 10 quotes on page 2 (total: 20)
...
2026-06-18 20:19:22 - INFO - Found 10 quotes on page 10 (total: 100)
2026-06-18 20:19:22 - INFO - Saved 100 quotes to output.csv

Done! Scraped 100 quotes -> output.csv
```

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone git@github.com:Cospamos/Web-Scraper-CSV-Export.git
cd Web-Scraper-CSV-Export
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the scraper

```bash
python scraper.py
```

The file `output.csv` will be created in the same directory.

---

## Project Structure

```
Web-Scraper-CSV-Export/
├── scraper.py          # Main scraper script
├── output.csv          # Example output (100 quotes)
├── requirements.txt    # pip dependencies
├── libraries.txt       # Description of all installed libraries
├── .gitignore
└── README.md
```

---

## Tech Stack

| Library | Purpose |
|---|---|
| `requests` | Fetch HTML pages from the web |
| `beautifulsoup4` | Parse HTML and extract quotes, authors, tags |
| `csv` | Built-in module — write structured data to CSV |
| `logging` | Built-in module — structured log output |
