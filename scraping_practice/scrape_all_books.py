import os
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

all_books = []

# Loop through pages 1 to 50
for page in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
   # Retry up to 3 times if a page hangs or times out
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=10)
            response.encoding = "utf-8"  # Keeps the £ symbol clean
            break
        except requests.exceptions.RequestException:
            print(f"Page {page} timed out, retrying ({attempt + 1}/3)...")
            time.sleep(2)

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.find("h3").find("a")["title"]
        price = book.find("p", class_="price_color").text
        
        # The class list looks like ['star-rating', 'Three'], so index [1] is the rating
        rating = book.find("p", class_="star-rating")["class"][1]
        
        # .strip() removes extra spaces and newlines around "In stock"
        availability = book.find("p", class_="instock availability").text.strip()

        all_books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

    print(f"Scraped page {page}/50...")
    time.sleep(1)  # Polite 1-second pause between requests

# Make sure the 'data' folder exists, then save to CSV
os.makedirs("data", exist_ok=True)
df = pd.DataFrame(all_books)
df.to_csv("data/books.csv", index=False, encoding="utf-8-sig")

print(f"\nDone! Saved {len(df)} books to data/books.csv")