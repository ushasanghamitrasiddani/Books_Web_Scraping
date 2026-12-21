import os
import time
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://quotes.toscrape.com/"
url = base_url
all_quotes = []
page_count = 0

while url:
    response = None
    # Retry up to 3 times if a page times out
    for attempt in range(1, 4):
        try:
            response = requests.get(url, timeout=20)
            response.encoding = "utf-8"
            if response.status_code == 200:
                break
            print(f"Status {response.status_code} for {url}, retrying ({attempt}/3)...")
        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt}/3 failed for {url}: {e}")
            time.sleep(2)

    if response is None or response.status_code != 200:
        print(f"Stopping: could not fetch {url} after 3 attempts.")
        break

    page_count += 1
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        text_tag = q.find("span", class_="text")
        author_tag = q.find("small", class_="author")
        tag_elements = q.find_all("a", class_="tag")

        quote_text = text_tag.text.strip() if text_tag else "N/A"
        author = author_tag.text.strip() if author_tag else "Unknown"
        tags = ", ".join(tag.text.strip() for tag in tag_elements)

        all_quotes.append({
            "Quote": quote_text,
            "Author": author,
            "Tags": tags
        })

    print(f"Scraped page {page_count} ({len(quotes)} quotes)...")

    next_btn = soup.find("li", class_="next")
    if next_btn and next_btn.find("a"):
        next_href = next_btn.find("a")["href"]
        url = urljoin(base_url, next_href)
        time.sleep(1)
    else:
        url = None

os.makedirs("data", exist_ok=True)
df = pd.DataFrame(all_quotes)
df.to_csv("data/quotes.csv", index=False, encoding="utf-8-sig")

print(f"\nDone! Scraped {page_count} pages and saved {len(df)} quotes to data/quotes.csv")