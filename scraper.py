import csv
import logging
import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
OUTPUT_FILE = "output.csv"
REQUEST_DELAY = 0.5  # seconds between requests to be polite

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def get_page(url: str) -> BeautifulSoup | None:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, "html.parser")
    except requests.RequestException as e:
        logger.error("Failed to fetch %s: %s", url, e)
        return None


def parse_quotes(soup: BeautifulSoup) -> list[dict]:
    quotes = []
    for block in soup.select("div.quote"):
        text_tag = block.select_one("span.text")
        author_tag = block.select_one("small.author")
        tag_elements = block.select("a.tag")

        if not text_tag or not author_tag:
            continue

        quotes.append({
            "quote": text_tag.get_text(strip=True).strip("“”"),
            "author": author_tag.get_text(strip=True),
            "tags": ", ".join(tag.get_text(strip=True) for tag in tag_elements),
        })
    return quotes


def get_next_page(soup: BeautifulSoup) -> str | None:
    next_btn = soup.select_one("li.next > a")
    if next_btn and next_btn.get("href"):
        return BASE_URL + next_btn["href"]
    return None


def scrape_all_quotes() -> list[dict]:
    all_quotes = []
    url = BASE_URL
    page = 1

    while url:
        logger.info("Scraping page %d: %s", page, url)
        soup = get_page(url)
        if soup is None:
            logger.error("Stopping early due to fetch error on page %d.", page)
            break

        quotes = parse_quotes(soup)
        all_quotes.extend(quotes)
        logger.info("Found %d quotes on page %d (total: %d)", len(quotes), page, len(all_quotes))

        url = get_next_page(soup)
        page += 1

        if url:
            time.sleep(REQUEST_DELAY)

    return all_quotes


def save_to_csv(quotes: list[dict], filepath: str) -> None:
    if not quotes:
        logger.warning("No quotes to save.")
        return

    fieldnames = ["quote", "author", "tags"]
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(quotes)

    logger.info("Saved %d quotes to %s", len(quotes), filepath)


def main() -> None:
    logger.info("Starting scraper for %s", BASE_URL)
    quotes = scrape_all_quotes()

    if quotes:
        save_to_csv(quotes, OUTPUT_FILE)
        print(f"\nDone! Scraped {len(quotes)} quotes -> {OUTPUT_FILE}")
    else:
        print("\nNo quotes were scraped. Check the logs above.")


if __name__ == "__main__":
    main()
