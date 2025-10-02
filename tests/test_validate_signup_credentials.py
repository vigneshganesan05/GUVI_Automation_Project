import pytest
import time
from pages.guvi_homepage import GuviHomePage
from pages.signup_page import SignupPage
from utils.config import BASE_URL
from utils.logger import logger

def test_signup_valid_credentials(driver):
    """
    Test Case 5:
    Purpose: Verify that a user can successfully sign up with valid credentials
    and proceed past the optional profile setup by clicking 'Maybe Later'.

    Steps:
    1. Open the GUVI homepage.
    2. Click on the Sign-Up button to navigate to the Sign-Up page.
    3. Enter valid signup credentials (fullname, email, password, mobile).
    4. Submit the Sign-Up form.
    5. On the next page, click 'Maybe Later' to skip profile setup.

    Expected Outcome:
    - User should be redirected to the /register/ URL after account creation.
    """

    # Open homepage and go to signup page
    homepage = GuviHomePage(driver)
    logger.info("Opening GUVI homepage...")
    homepage.open_homepage()

    logger.info("Clicking Sign-Up button on homepage...")
    homepage.click_signup()
    time.sleep(2)

    # Complete signup flow
    signup_page = SignupPage(driver)
    logger.info("Filling signup form with valid credentials...")
    signup_page.complete_signup_with_maybe_later(
        fullname="Vignesh Ganesan",
        email="vignesh.g.userconnect96@gmail.com",  # make sure this is unique each run
        password="vg@guvi123",
        mobile="9040008091"
    )

    # Verify redirected URL
    expected_url = BASE_URL + "/register/"
    current_url = driver.current_url
    logger.info(f"Redirected URL after signup: {current_url}")

    if expected_url in current_url:
        logger.info("Signup successful. User redirected to /register/ page.")
    else:
        logger.error(f"Signup failed! Expected {expected_url}, but got {current_url}")
    assert expected_url in current_url, f"Expected {expected_url}, got {current_url}"
