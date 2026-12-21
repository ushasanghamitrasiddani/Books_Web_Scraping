# Web Scraping Week 1 Notes

## `requests` vs. Playwright
- **`requests` + `BeautifulSoup`**: Fast and lightweight; best for static pages where the data is already inside the initial HTML response.
- **Playwright**: Launches a real browser to run JavaScript and wait for dynamic content (like `quotes.toscrape.com/js/`), but is slower and heavier.
- **Rule of thumb**: Try `requests` first and switch to Playwright only when the data is missing from the raw HTML.

## `robots.txt`
- A plain-text file at `https://<domain>/robots.txt` telling crawlers which paths are `Allow`ed or `Disallow`ed (and sometimes setting a `Crawl-delay`).
- Checked on GitHub (`github.com/robots.txt`), which uses wildcards (`*`) and end-of-URL markers (`$`) in `Allow:` rules for specific query paths.

## Pre-Scraping Checklist for a Real Site
1. Check for an official API or downloadable dataset first.
2. Read `robots.txt` and Terms of Service.
3. Inspect the page/Network tab to see if it's static HTML, a JSON API, or JS-rendered.
4. Add polite pauses (`time.sleep()`) and handle errors/timeouts with logging.
5. Avoid scraping private data behind logins or paywalls.