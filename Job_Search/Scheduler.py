# worker/scheduler.py
from apscheduler.schedulers.background import BackgroundScheduler
from scrapers.linkedin_scraper import scrape_linkedin
import logging

logger = logging.getLogger(__name__)

def job_wrapper():
    try:
        count = scrape_linkedin("python developer", location="India", max_pages=3)
        logger.info("Scraped %d jobs", count)
    except Exception as e:
        logger.exception("Error in scheduled job: %s", e)

def start_scheduler():
    scheduler = BackgroundScheduler()
    # run every 5 minutes (adjust as needed); choose interval < dashboard refresh
    scheduler.add_job(job_wrapper, 'interval', minutes=5, id='linkedin_scrape')
    scheduler.start()
    return scheduler

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    start_scheduler()
    import time
    while True:
        time.sleep(60)
