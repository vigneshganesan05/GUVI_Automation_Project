import time
from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class SigninPage(BasePage):
    EMAIL_INPUT = (By.XPATH, "//input[@id='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    LOGIN_BUTTON = (By.XPATH, "//a[text()='Login']")
    ERROR_MESSAGE = (By.XPATH, "//div[@class='invalid-feedback']")

    def __init__(self, driver):
        BasePage.__init__(self, driver)

    def enter_email(self, email):
        self.enter_text(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login_with_credentials(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
        time.sleep(2)

    def get_error_message(self):

        element = self.find_element(self.ERROR_MESSAGE)
        if element:
            return element.text.strip()
        return ""
