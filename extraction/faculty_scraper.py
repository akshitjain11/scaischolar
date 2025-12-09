# extraction/faculty_scraper.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import (
    NoSuchElementException,
    ElementClickInterceptedException,
)
from webdriver_manager.chrome import ChromeDriverManager
import time


def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()), options=options
    )


def scrape_faculty(url: str, wait_time: int = 7):
    """
    Scrape faculty names from any ASU engineering directory page.
    The parsing logic is identical for SCAI, CIDSE, SEMTE, etc.
    """

    names = set()
    driver = setup_driver()

    try:
        driver.get(url)
        time.sleep(wait_time)

        while True:
            # 1. collect names on current page
            elements = driver.find_elements(By.CSS_SELECTOR, "a.person-name")
            for el in elements:
                name = el.text.strip()
                if name:
                    names.add(name)

            # 2. attempt next page
            try:
                next_btn = driver.find_element(
                    By.CSS_SELECTOR, 'button[aria-label="Next Page"]'
                )
                if next_btn.get_attribute("aria-disabled") == "true":
                    break

                driver.execute_script("arguments[0].click();", next_btn)
                time.sleep(wait_time)

            except (NoSuchElementException, ElementClickInterceptedException):
                break

    finally:
        driver.quit()

    return names


__all__ = ["scrape_faculty"]
