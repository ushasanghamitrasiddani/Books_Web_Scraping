from playwright.sync_api import sync_playwright

url = "https://quotes.toscrape.com/js/"

with sync_playwright() as p:
    # Launch a headless Chromium browser
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    # Open the page and wait until the JavaScript renders the quotes
    page.goto(url)
    page.wait_for_selector("div.quote")

    quotes = page.locator("div.quote")
    count = quotes.count()
    print(f"Quotes found with Playwright: {count}\n")

    for i in range(count):
        quote = quotes.nth(i)
        text = quote.locator("span.text").inner_text()
        author = quote.locator("small.author").inner_text()
        tags = quote.locator("a.tag").all_inner_texts()
        print(f"{i + 1}. {text} — {author} | Tags: {', '.join(tags)}")

    browser.close()