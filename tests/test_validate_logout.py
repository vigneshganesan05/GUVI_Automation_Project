import pytest
import time
from pages.guvi_homepage import GuviHomePage
from pages.signin_page import SigninPage
from utils.config import BASE_URL
from utils.logger import logger


def test_validate_logout(driver):
    """
    Test Case 10:
    Purpose: Verify logout functionality after logging in with valid credentials.

    Steps:
    1. Open the GUVI homepage.
    2. Click on the Login button.
    3. Enter valid login credentials and sign in.
    4. Click the profile icon in the top-right corner.
    5. Select the 'Sign Out' option.

    Expected Outcome:
    - User should be logged out successfully.
    - The redirected page should be the login page or homepage.
    """

    # Step 1 & 2: Open homepage and click Login
    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()
    logger.info("Clicking Login button...")
    homepage.click_login()
    time.sleep(2)

    # Step 3: Perform login
    signin_page = SigninPage(driver)
    logger.info("Logging in with valid credentials...")
    signin_page.login_with_credentials(
        email="vignesh.g.connects@gmail.com",
        password="vg@guvi123"
    )
    time.sleep(3)

    # Step 4 & 5: Perform logout
    logger.info("Clicking profile icon...")
    homepage.click_profile_icon()
    time.sleep(1)
    logger.info("Clicking Logout button...")
    homepage.click_logout()
    time.sleep(3)

    # Validation: Confirm logout
    current_url = driver.current_url
    logger.info(f"Current URL after logout: {current_url}")

    if BASE_URL in current_url:
        logger.info("Logout successful. User redirected to homepage.")
    else:
        logger.error(f"Logout failed. Expected homepage but got {current_url}")

    assert BASE_URL in current_url, f"Expected to be redirected to homepage, but got {current_url}"
