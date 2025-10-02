import pytest
from pages.guvi_homepage import GuviHomePage
from utils.config import BASE_URL
from utils.logger import logger

def test_validate_signup_button(driver):
    """
    Test Case 4:
    Purpose: Check if the Sign-Up button is visible, clickable,
    and confirm it redirects to the Sign-Up page.

    Steps followed:
    1. Open the GUVI homepage.
    2. Find the Sign-Up button on the page.
    3. Check if the button is visible to the user.
    4. Check if the button is enabled (clickable).
    5. Perform a click action on the Sign-Up button.
    6. Validate the redirected URL.

    Expected Outcome:
    - The Sign-Up button should be visible.
    - The button should be clickable.
    - After clicking, it should redirect to https://www.guvi.in/register/.
    """

    # Open the homepage
    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()

    # Find the Sign-Up button
    signup_button = homepage.find_element(homepage.SIGNUP_BUTTON)

    # Check visibility
    if signup_button and signup_button.is_displayed():
        logger.info("Sign-Up button is visible.")
    else:
        logger.error("Sign-Up button is NOT visible.")
    assert signup_button and signup_button.is_displayed(), "Sign-Up button should be visible."

    # Check clickability
    if signup_button and signup_button.is_enabled():
        logger.info("Sign-Up button is clickable.")
    else:
        logger.error("Sign-Up button is NOT clickable.")
    assert signup_button and signup_button.is_enabled(), "Sign-Up button should be clickable."

    # Click Sign-Up
    homepage.click_signup()
    logger.info("Sign-Up button clicked successfully.")

    # Validate redirected URL
    expected_url = BASE_URL + "/register/"
    current_url = driver.current_url
    logger.info(f"Current URL after clicking: {current_url}")
    assert current_url == expected_url, f"Expected {expected_url}, but got {current_url}"
