import sqlite3
from datetime import datetime

DB_PATH = "data/prices.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS price_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            title TEXT NOT NULL,
            price TEXT NOT NULL,
            scraped_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_price(product):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO price_history (url, title, price, scraped_at)
        VALUES (?, ?, ?, ?)
    """, (
        product["url"],
        product["title"],
        product["price"],
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()