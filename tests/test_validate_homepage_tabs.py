import time
import pytest
from pages.guvi_homepage import GuviHomePage
from utils.logger import logger

def test_validate_homepage_tabs(driver):
    """
    Test Case 8:
    Purpose: Verify that the main navigation menu items ("Courses", "LIVE Classes", and "Practice")
    are visible and accessible on the GUVI homepage.

    Steps:
    1. Open the GUVI homepage.
    2. Check if the "Courses" tab is displayed.
    3. Check if the "LIVE Classes" tab is displayed.
    4. Check if the "Practice" tab is displayed.

    Expected Outcome:
    - All three tabs should be visible and accessible.
    """

    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()
    time.sleep(3)

    # Validate visibility of each tab
    if homepage.is_courses_tab_visible():
        logger.info("Courses tab is visible.")
    else:
        logger.error("Courses tab is NOT visible.")
    assert homepage.is_courses_tab_visible(), "Courses tab should be visible."

    if homepage.is_live_classes_tab_visible():
        logger.info("LIVE Classes tab is visible.")
    else:
        logger.error("LIVE Classes tab is NOT visible.")
    assert homepage.is_live_classes_tab_visible(), "LIVE Classes tab should be visible."

    if homepage.is_practice_tab_visible():
        logger.info("Practice tab is visible.")
    else:
        logger.error("Practice tab is NOT visible.")
    assert homepage.is_practice_tab_visible(), "Practice tab should be visible."

    logger.info("All navigation tabs (Courses, LIVE Classes, Practice) are visible.")

