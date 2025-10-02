import time

from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class SignupPage(BasePage):
    FULLNAME_INPUT = (By.XPATH, "//input[@id='name']")
    EMAIL_INPUT = (By.XPATH, "//input[@id='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    MOBILE_INPUT = (By.XPATH, "//input[@id='mobileNumber']")
    SIGNUP_BUTTON = (By.XPATH, "//a[text()='Sign Up']")
    MAYBE_LATER_BUTTON = (By.XPATH, "//a[@id='laterBtn']")

    def __init__(self, driver):
        BasePage.__init__(self, driver)

    def enter_fullname(self, fullname):
        self.enter_text(self.FULLNAME_INPUT, fullname)

    def enter_email(self, email):
        self.enter_text(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.enter_text(self.PASSWORD_INPUT, password)

    def enter_mobile(self, mobile):
        self.enter_text(self.MOBILE_INPUT, mobile)

    def click_signup(self):
        self.click(self.SIGNUP_BUTTON)

    def click_maybe_later(self):
        self.click(self.MAYBE_LATER_BUTTON)

    def complete_signup_with_maybe_later(self, fullname, email, password, mobile):
        self.enter_fullname(fullname)
        self.enter_email(email)
        self.enter_password(password)
        self.enter_mobile(mobile)
        self.click_signup()
        time.sleep(3)
        self.click_maybe_later()
        time.sleep(3)
