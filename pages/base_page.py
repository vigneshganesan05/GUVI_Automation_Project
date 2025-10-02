import time
from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def visit(self, url):
        """Navigate to a given URL."""
        try:
            self.driver.get(url)
            time.sleep(2)  # wait for page load
        except Exception as e:
            raise Exception(f"Error visiting URL {url}: {e}") from e

    def find_element(self, locator):
        """Find and return a web element using the given locator."""
        try:
            time.sleep(2)
            return self.driver.find_element(*locator)
        except NoSuchElementException as e:
            raise NoSuchElementException(f"Element not found: {locator}") from e

    def click(self, locator):
        """Click on a web element."""
        try:
            element = self.find_element(locator)
            element.click()
            time.sleep(1)
        except ElementClickInterceptedException as e:
            raise ElementClickInterceptedException(f"Could not click element: {locator}") from e
        except Exception as e:
            raise Exception(f"Unexpected error while clicking {locator}: {e}") from e

    def enter_text(self, locator, text):
        """Clear the input field and enter the given text."""
        try:
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)
            time.sleep(1)
        except Exception as e:
            raise Exception(f"Error entering text into {locator}: {e}") from e

    def get_title(self):
        """Return the current page title."""
        try:
            return self.driver.title
        except Exception as e:
            raise Exception(f"Error getting page title: {e}") from e

    def get_url(self):
        """Return the current page URL."""
        try:
            return self.driver.current_url
        except Exception as e:
            raise Exception(f"Error getting current URL: {e}") from e
