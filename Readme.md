# Books & Quotes Web Scraping

A Python web scraping practice project covering static HTML parsing, pagination, error handling, logging, and JavaScript-rendered pages using [books.toscrape.com](https://books.toscrape.com/) and [quotes.toscrape.com](https://quotes.toscrape.com/).

## Tech Stack
- **Python**
- **`requests` & `BeautifulSoup` (`beautifulsoup4`)** — HTTP requests and static HTML parsing
- **`pandas`** — Data structuring and CSV export
- **`playwright`** — Headless browser automation for JavaScript-rendered pages
- **`logging`** — Timestamped run and error tracking

## Project Structure
```text
Books_Web_Scraping/
├── data/
│   ├── books.csv                 # 1,000 scraped books (Title, Price, Rating, Availability)
│   └── quotes.csv                # 100 scraped quotes (Quote, Author, Tags)
├── scraping_practice/
│   ├── books_page1.py            # Day 2: scrapes titles and prices from page 1
│   ├── scrape_all_books.py       # Days 3–4: scrapes 50 pages with error handling & logging
│   ├── scrape_quotes.py          # Day 5: scrapes all pages via "Next" button pagination
│   ├── quotes_js.py              # Day 6: scrapes JS-rendered quotes with Playwright
│   └── notes.md                  # Day 7: requests vs. Playwright, robots.txt & checklist
├── requirements.txt              # Project dependencies
├── scraper.log                   # Run log for scrape_all_books.py
└── Readme.md
```

## Week 1 Highlights
- **Static Scraping (`books_page1.py`, `scrape_all_books.py`):** Extracted book titles (from the `title` attribute), prices (UTF-8 encoded), star ratings, and stock availability across 50 pages (1,000 books).
- **Resilience & Logging:** Added HTTP status checks, `timeout` handling, `try/except`, `None` guards for missing HTML tags, and file logging to `scraper.log`.
- **Dynamic Pagination (`scrape_quotes.py`):** Followed the `"Next"` link across all 10 pages without hard-coding the page count, with retry logic for slow responses.
- **JavaScript Rendering (`quotes_js.py`):** Used Playwright to run a headless Chromium browser and wait for client-side content on `quotes.toscrape.com/js/`.
- **Ethics & Research (`notes.md`):** Documented `requests` vs. Playwright trade-offs, inspected GitHub's `robots.txt`, and drafted a pre-scraping checklist.

## How to Run (Windows PowerShell)
```powershell
# 1. Clone the repository
git clone [https://github.com/ushasanghamitrasiddani/Books_Web_Scraping.git](https://github.com/ushasanghamitrasiddani/Books_Web_Scraping.git)
cd Books_Web_Scraping

# 2. Create and activate the virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies and Playwright browsers
pip install -r requirements.txt
playwright install

# 4. Run any scraper
python scraping_practice/books_page1.py
python scraping_practice/scrape_all_books.py
python scraping_practice/scrape_quotes.py
python scraping_practice/quotes_js.py
```

## Status
**Week 1 Complete** — Data cleaning and analysis coming next.