import logging
import os
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Set up logging to a file
logging.basicConfig(
    filename="scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def scrape_page(url):
    """Fetch and parse a single page. Returns a list of book dicts."""
    try:
        response = requests.get(url, timeout=10)
        response.encoding = "utf-8"

        # Check status code
        if response.status_code != 200:
            logging.error(f"Bad status code {response.status_code} for URL: {url}")
            print(f"Skipping {url} (Status code: {response.status_code})")
            return []

    except requests.exceptions.RequestException as e:
        logging.error(f"Request failed for {url}: {e}")
        print(f"Request failed for {url}. Logged to scraper.log.")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")
    page_books = []

    for book in books:
        # Safely extract each element using "if tag is not None"
        title_tag = book.find("h3").find("a") if book.find("h3") is not None else None
        title = title_tag["title"] if title_tag is not None and title_tag.has_attr("title") else "Unknown Title"

        price_tag = book.find("p", class_="price_color")
        price = price_tag.text.strip() if price_tag is not None else "N/A"

        rating_tag = book.find("p", class_="star-rating")
        rating = rating_tag["class"][1] if rating_tag is not None and len(rating_tag["class"]) > 1 else "No Rating"

        avail_tag = book.find("p", class_="instock availability")
        availability = avail_tag.text.strip() if avail_tag is not None else "Unknown"

        page_books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

    logging.info(f"Successfully scraped {len(page_books)} books from {url}")
    return page_books


all_books = []

# Deliberately broken URLs to test error handling (remove or comment out after testing)
test_urls = [
    "https://books.toscrape.com/catalogue/page-999.html",      # Triggers 404 status code
    "https://this-site-does-not-exist-12345.com/page-1.html",  # Triggers connection error
    "https://books.toscrape.com/catalogue/page-1.html"         # Valid page
]

for url in test_urls:
    books_found = scrape_page(url)
    all_books.extend(books_found)
    time.sleep(1)

os.makedirs("data", exist_ok=True)
df = pd.DataFrame(all_books)
df.to_csv("data/books.csv", index=False, encoding="utf-8-sig")

print(f"\nDone! Saved {len(df)} books. Check scraper.log for details.")