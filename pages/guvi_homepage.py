from pages.base_page import BasePage
from utils.config import BASE_URL
from selenium.webdriver.common.by import By


class GuviHomePage(BasePage):
    # Existing locators
    LOGIN_BUTTON = (By.XPATH, "//*[@id='login-btn']")
    SIGNUP_BUTTON = (By.XPATH, "//a[text()='Sign up']")

    # Test Case 8 locators - Header menu items
    COURSES_TAB = (By.XPATH, "//a[@href='/courses/']")
    LIVE_CLASSES_TAB = (By.XPATH, "//p[@id='liveclasseslink']")
    PRACTICE_TAB = (By.XPATH, "//p[@id='practiceslink']")

    # Test Case 9 locator - Dobby Assistant
    DOBBY_ASSISTANT = (By.XPATH, "//img[@id='chateleon-container-gif-0']")


    # Test Case 10 locators - Profile and Logout
    PROFILE_ICON = (By.XPATH, "//img[@alt='profile']")
    LOGOUT_BUTTON = (By.XPATH, "//div[text()='Sign Out']")


    def __init__(self, driver):
        BasePage.__init__(self, driver)

    def open_homepage(self):
        self.visit(BASE_URL)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def click_signup(self):
        self.click(self.SIGNUP_BUTTON)

    def get_homepage_title(self):
        return self.get_title()

    def get_homepage_url(self):
        return self.get_url()

    # Helper methods for Test Case 8
    def is_courses_tab_visible(self):
        element = self.find_element(self.COURSES_TAB)
        return element and element.is_displayed()

    def is_live_classes_tab_visible(self):
        element = self.find_element(self.LIVE_CLASSES_TAB)
        return element and element.is_displayed()

    def is_practice_tab_visible(self):
        element = self.find_element(self.PRACTICE_TAB)
        return element and element.is_displayed()

    # Helper method for Test Case 9
    def is_dobby_assistant_visible(self):
        element = self.find_element(self.DOBBY_ASSISTANT)
        return element and element.is_displayed()

        # Helper methods for Test Case 10

    def click_profile_icon(self):
        self.click(self.PROFILE_ICON)

    def click_logout(self):
        self.click(self.LOGOUT_BUTTON)