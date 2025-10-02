import pytest
from pages.guvi_homepage import GuviHomePage
from utils.config import EXPECTED_TITLE
from utils.logger import logger

def test_validate_title(driver):
    """
    Test Case 2:
    Purpose: Validate that the GUVI homepage title is correct.

    Steps:
    1. Open the GUVI homepage.
    2. Get the page title.
    3. Compare it with the EXPECTED_TITLE from config.

    Expected Outcome:
    - The homepage title should exactly match EXPECTED_TITLE.
    """

    # Step 1: Open the homepage
    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()

    # Step 2: Get the page title
    current_title = homepage.get_homepage_title()
    logger.info(f"Current Title: {current_title}")

    # Step 3: Validate the page title
    if not current_title:
        logger.error("Failed to fetch current title.")
    assert current_title, "Failed to fetch current title."

    if current_title == EXPECTED_TITLE:
        logger.info("Title is correct!")
    else:
        logger.error(f"Title did not match! Expected: {EXPECTED_TITLE}, Got: {current_title}")
    assert current_title == EXPECTED_TITLE, f"Title did not match! Expected: {EXPECTED_TITLE}, Got: {current_title}"
