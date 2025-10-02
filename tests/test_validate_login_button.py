import pytest
from pages.guvi_homepage import GuviHomePage
from utils.logger import logger

def test_validate_login_button(driver):
    """
    Test Case 3:
    Purpose: Check if the Login button is present, visible, clickable,
    and confirm that it can be clicked without issues.

    Steps followed:
    1. Open the GUVI homepage.
    2. Find the Login button on the page.
    3. Check if the button is visible to the user.
    4. Check if the button is enabled (clickable).
    5. Perform a click action on the Login button.

    Expected Outcome:
    - The Login button should appear on the homepage.
    - The button should be clickable.
    - Clicking the button should work successfully.
    """

    # Open the homepage
    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()

    # Find the Login button
    login_button = homepage.find_element(homepage.LOGIN_BUTTON)

    # Check if the Login button is visible
    if login_button and login_button.is_displayed():
        logger.info("Login button is visible.")
    else:
        logger.error("Login button is NOT visible.")
    assert login_button and login_button.is_displayed(), "Login button should be visible."

    # Check if the Login button is clickable
    if login_button and login_button.is_enabled():
        logger.info("Login button is clickable.")
    else:
        logger.error("Login button is NOT clickable.")
    assert login_button and login_button.is_enabled(), "Login button should be clickable."

    # Click the Login button
    homepage.click_login()
    logger.info("Login button clicked successfully.")
