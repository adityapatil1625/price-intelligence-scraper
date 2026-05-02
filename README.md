# 🛒 Price Intelligence Scraper

A backend system that tracks product prices from dynamic e-commerce pages using Playwright and exposes a REST API for querying price history.

---

## 🚀 Features

- Scrapes JS-rendered pages using Playwright
- Tracks price history over time
- REST API built with FastAPI
- Multi-product tracking
- Scheduled scraping using APScheduler
- SQLite database for lightweight storage

---

## 🏗️ Tech Stack

- Python
- Playwright
- FastAPI
- SQLite
- APScheduler

---

## 📦 Project Structure
price-intelligence-scraper/
├── app/
│ ├── main.py
│ ├── scraper.py
│ ├── database.py
│ ├── scheduler.py
│ ├── products.py
├── data/
├── run_scheduler.py
├── requirements.txt
├── README.md

---

## ⚡ Setup

```bash
git clone <your-repo-url>
cd price-intelligence-scraper

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
playwright install

▶️ Run API
uvicorn app.main:app --reload

Open:

http://127.0.0.1:8000/docs
🔁 Run Scheduler
python -m app.scheduler

OR auto-run:

python run_scheduler.py
📡 API Endpoints
Endpoint	Description
GET /	Health check
GET /prices	All price history
GET /prices/{title}	Price history by product
POST /scrape	Scrape single product
POST /scrape-all	Scrape all tracked products