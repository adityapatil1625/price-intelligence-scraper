from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool
import sqlite3

from app.scraper import scrape_product
from app.database import init_db, save_price
from app.products import TRACKED_PRODUCTS

app = FastAPI()


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def home():
    return {"message": "Price Tracker API is running 🚀"}


@app.get("/prices")
def get_prices():
    conn = sqlite3.connect("data/prices.db")
    cursor = conn.cursor()

    rows = cursor.execute("""
        SELECT url, title, price, scraped_at
        FROM price_history
        ORDER BY scraped_at DESC
    """).fetchall()

    conn.close()

    return [
        {
            "url": row[0],
            "title": row[1],
            "price": row[2],
            "scraped_at": row[3]
        }
        for row in rows
    ]


@app.post("/scrape")
async def scrape_and_save(url: str):
    product = await run_in_threadpool(scrape_product, url)
    save_price(product)

    return {
        "message": "Product scraped and saved successfully",
        "data": product
    }

@app.get("/prices/{title}")
def get_price_history(title: str):
    conn = sqlite3.connect("data/prices.db")
    cursor = conn.cursor()

    rows = cursor.execute("""
        SELECT url, title, price, scraped_at
        FROM price_history
        WHERE title LIKE ?
        ORDER BY scraped_at DESC
    """, (f"%{title}%",)).fetchall()

    conn.close()

    return [
        {
            "url": row[0],
            "title": row[1],
            "price": row[2],
            "scraped_at": row[3]
        }
        for row in rows
    ]

@app.post("/scrape-all")
async def scrape_all_products():
    results = []
    failed = []

    for url in TRACKED_PRODUCTS:
        try:
            product = await run_in_threadpool(scrape_product, url)
            save_price(product)
            results.append(product)

        except Exception as e:
            failed.append({
                "url": url,
                "error": str(e)
            })

    return {
        "message": "Scrape-all completed",
        "success_count": len(results),
        "failed_count": len(failed),
        "data": results,
        "failed": failed
    }