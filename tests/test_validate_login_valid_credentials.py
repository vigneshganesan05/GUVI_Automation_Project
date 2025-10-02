import pytest
import time
from pages.guvi_homepage import GuviHomePage
from pages.signin_page import SigninPage
from utils.config import BASE_URL
from utils.logger import logger

def test_login_valid_credentials(driver):
    """
    Test Case 6:
    Purpose: Verify login functionality with valid credentials.

    Steps:
    1. Open the GUVI homepage.
    2. Click on the Login button.
    3. Enter valid email and password on the Sign-In page.
    4. Click on the Login button to sign in.

    Expected Outcome:
    - User should be successfully logged in.
    - The redirected URL should point to the courses/dashboard page.
    """

    # Open homepage and navigate to login
    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()

    logger.info("Clicking Login button on homepage...")
    homepage.click_login()
    time.sleep(2)

    # Perform login with valid credentials
    signin_page = SigninPage(driver)
    logger.info("Entering valid login credentials...")
    signin_page.login_with_credentials(
        email="vignesh.g.connects@gmail.com",
        password="vg@guvi123"
    )

    # Validate successful login by checking URL
    current_url = driver.current_url
    logger.info(f"Current URL after login: {current_url}")

    if "/courses/" in current_url:
        logger.info("Login successful. User redirected to courses page.")
    else:
        logger.error(f"Login failed! Expected to be redirected to courses page, but got {current_url}")
    assert "/courses/" in current_url, f"Expected to be redirected to courses page, but got {current_url}"
