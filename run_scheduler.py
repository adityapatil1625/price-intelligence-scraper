from apscheduler.schedulers.blocking import BlockingScheduler
from app.scheduler import run_scheduled_scrape

scheduler = BlockingScheduler()

scheduler.add_job(run_scheduled_scrape, "interval", minutes=5)

print("Price tracker scheduler started. Scraping every 5 minutes...")

scheduler.start()