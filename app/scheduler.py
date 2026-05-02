from app.scraper import scrape_product
from app.database import init_db, save_price
from app.products import TRACKED_PRODUCTS


def run_scheduled_scrape():
    init_db()

    results = []

    for url in TRACKED_PRODUCTS:
        try:
            product = scrape_product(url)
            save_price(product)
            results.append(product)
        except Exception as e:
            print(f"Failed: {url} | Error: {e}")

    print(f"Scheduled scrape completed. Saved {len(results)} products.")
    return results


if __name__ == "__main__":
    run_scheduled_scrape()