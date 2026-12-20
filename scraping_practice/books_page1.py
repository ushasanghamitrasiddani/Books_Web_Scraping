import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

# 1. Download the page
response = requests.get(url)
response.encoding = "utf-8"  # Fixes the Â£ symbol
print(f"Status Code: {response.status_code}")

# 2. Parse the HTML
soup = BeautifulSoup(response.text, "html.parser")

# 3. Find all 20 book cards on the page
books = soup.find_all("article", class_="product_pod")

# 4. Extract and print title and price for each book
for i, book in enumerate(books, start=1):
    # Full title is stored in the 'title' attribute of the <a> tag inside <h3>
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text
    print(f"{i}. {title} - {price}")