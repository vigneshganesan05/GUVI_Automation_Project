import pytest
from pages.guvi_homepage import GuviHomePage
from utils.config import BASE_URL
from utils.logger import logger

def test_validate_url(driver):
    """
    Test Case 1:
    Purpose: Validate that the GUVI homepage URL loads correctly.

    Steps:
    1. Open the GUVI homepage.
    2. Fetch the current URL from the browser.
    3. Compare it with the expected BASE_URL.

    Expected Outcome:
    - The current URL should match the BASE_URL.
    """

    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()

    current_url = homepage.get_homepage_url()
    logger.info(f"Current URL: {current_url}")

    if not current_url:
        logger.error("Failed to fetch current URL.")
    assert current_url, "Failed to fetch current URL."

    if BASE_URL in current_url:
        logger.info("URL loaded successfully.")
    else:
        logger.error(f"URL did not load correctly. Expected {BASE_URL}, Got {current_url}")
    assert BASE_URL in current_url, f"URL did not load correctly. Expected {BASE_URL}, Got {current_url}"
