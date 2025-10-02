import pytest
import time
from pages.guvi_homepage import GuviHomePage
from utils.logger import logger

def test_validate_dobby_assistant(driver):
    """
    Test Case 9:
    Purpose: Validate that the Dobby Guvi Assistant widget/chatbot is present on the homepage.

    Steps:
    1. Open the GUVI homepage.
    2. Check if the Dobby Assistant widget is visible.

    Expected Outcome:
    - The Dobby Guvi Assistant should be displayed on the page.
    """

    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()
    time.sleep(10)  # wait for assistant to load

    if homepage.is_dobby_assistant_visible():
        logger.info("Dobby Guvi Assistant is visible on the homepage.")
    else:
        logger.error("Dobby Guvi Assistant is NOT visible on the homepage.")
    assert homepage.is_dobby_assistant_visible(), "Dobby Assistant should be visible on the homepage."
