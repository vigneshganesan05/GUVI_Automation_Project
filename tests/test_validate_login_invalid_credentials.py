import pytest
import time
from pages.guvi_homepage import GuviHomePage
from pages.signin_page import SigninPage
from utils.logger import logger

def test_login_invalid_credentials(driver):
    """
    Test Case 7:
    Purpose: Verify login functionality with invalid credentials.

    Steps:
    1. Open the GUVI homepage.
    2. Click on the Login button.
    3. Enter invalid email and password on the Sign-In page.
    4. Attempt to login.
    5. Capture and validate the error message.

    Expected Outcome:
    - Login should fail.
    - An error message should be displayed on the page.
    """

    # Open homepage and go to login page
    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()

    logger.info("Clicking Login button on homepage...")
    homepage.click_login()
    time.sleep(2)

    # Perform login with invalid credentials
    signin_page = SigninPage(driver)
    logger.info("Entering invalid login credentials...")
    signin_page.login_with_credentials(
        email="vignesh.g.connet@gmail.com",   # invalid email
        password="vg@guvi123"
    )
    time.sleep(3)
    # Fetch error message
    error_message = signin_page.get_error_message()
    logger.info(f"Error message displayed: {error_message}")

    if error_message:
        logger.info("Invalid login correctly showed an error message.")
    else:
        logger.error("Login failed but no error message was displayed!")

    # Assert that error message is shown
    assert error_message != "", "Expected an error message for invalid login"
