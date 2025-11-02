# scrapers/linkedin_scraper.py
import time
import random
import logging
from datetime import datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from webdriver_utils import setup_webdriver  # your utility for chromedriver
from core.db import SessionLocal, upsert_jobs  # Your DB functions

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def wait_for(driver, by, selector, timeout=15):
    """Wait until a specific element is loaded."""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, selector))
    )


def scroll_full_page(driver, pause=1.0):
    """Scroll through the entire LinkedIn results page."""
    last_h = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(pause + random.uniform(0.3, 0.8))
        new_h = driver.execute_script("return document.body.scrollHeight")
        if new_h == last_h:
            break
        last_h = new_h


def parse_job_card(card):
    """Extract details from each job card."""
    from selenium.common.exceptions import NoSuchElementException

    job = {}
    try:
        job["title"] = card.find_element(By.CSS_SELECTOR, "h3").text.strip()
    except NoSuchElementException:
        job["title"] = None

    try:
        job["company"] = card.find_element(By.CSS_SELECTOR, "h4").text.strip()
    except NoSuchElementException:
        job["company"] = None

    try:
        job["location"] = card.find_element(
            By.CSS_SELECTOR, ".job-search-card__location"
        ).text.strip()
    except NoSuchElementException:
        job["location"] = None

    try:
        job["posted"] = card.find_element(By.CSS_SELECTOR, "time").text.strip()
    except NoSuchElementException:
        job["posted"] = None

    try:
        link_el = card.find_element(By.CSS_SELECTOR, "a")
        job["url"] = link_el.get_attribute("href")
    except Exception:
        job["url"] = None

    job["source"] = "LinkedIn"
    job["scraped_at"] = datetime.utcnow().isoformat()
    return job


def scrape_linkedin(search_query, location=None, max_pages=1):
    """
    Scrape LinkedIn job listings for a given query and location.
    Stores the latest jobs in the database.
    """
    logger.info(f"Starting LinkedIn scrape for: {search_query} | Location: {location}")

    # Use your webdriver_utils setup
    driver = setup_webdriver(headless=False)
    if not driver:
        logger.error("Failed to initialize WebDriver")
        return 0

    jobs = []
    seen_urls = set()

    try:
        base = "https://www.linkedin.com/jobs/search/"
        params = f"?keywords={search_query}"
        if location:
            params += f"&location={location}"

        driver.get(base + params)
        wait_for(driver, By.CSS_SELECTOR, "ul.jobs-search__results-list", timeout=20)
        scroll_full_page(driver, pause=1.5)

        cards = driver.find_elements(By.CSS_SELECTOR, "ul.jobs-search__results-list li")

        for card in cards:
            job = parse_job_card(card)
            if job["url"] and job["url"] not in seen_urls:
                seen_urls.add(job["url"])
                if job["title"]:
                    jobs.append(job)

        logger.info(f"✅ Scraped {len(jobs)} jobs successfully.")

    except Exception as e:
        logger.exception("❌ LinkedIn scrape failed: %s", e)

    finally:
        driver.quit()

    # Store in database
    if jobs:
        session = SessionLocal()
        inserted = upsert_jobs(session, jobs)
        logger.info(f"🗄️ Upserted {inserted} jobs into database.")
        session.close()

    return jobs
