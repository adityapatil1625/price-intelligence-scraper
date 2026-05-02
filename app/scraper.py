from playwright.sync_api import sync_playwright


def scrape_product(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        )

        page = context.new_page()

        page.goto(url, timeout=60000)
        page.wait_for_load_state("networkidle")

        title = page.locator("h1").first.inner_text()
        price = page.locator(".price_color").first.inner_text()

        browser.close()

        return {
            "url": url,
            "title": title,
            "price": price
        }