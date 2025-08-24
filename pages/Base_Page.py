from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ------------------------
    # Core Selenium Wrappers
    # ------------------------
    def find(self, locator):
        """Find a single element."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        """Find multiple elements."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        """Click an element after waiting for it to be clickable."""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except (TimeoutException, ElementClickInterceptedException):
            raise Exception(f"❌ Could not click on element with locator: {locator}")

    def type(self, locator, text, clear_first=True):
        """Send text to an input field."""
        element = self.find(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Get visible text of an element."""
        element = self.find(locator)
        return element.text.strip()

    def is_visible(self, locator):
        """Check if element is visible on the page."""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            return False

    def is_present(self, locator):
        """Check if element exists in DOM (visible or not)."""
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def is_enabled(self, locator):
        """Check if element is enabled."""
        element = self.find(locator)
        return element.is_enabled()

    # ------------------------
    # Advanced Actions
    # ------------------------
    def select_dropdown_by_text(self, locator, text):
        """Select option from dropdown by visible text."""
        element = self.find(locator)
        Select(element).select_by_visible_text(text)

    def select_dropdown_by_value(self, locator, value):
        """Select option from dropdown by value attribute."""
        element = self.find(locator)
        Select(element).select_by_value(value)

    def select_dropdown_by_index(self, locator, index):
        """Select option from dropdown by index."""
        element = self.find(locator)
        Select(element).select_by_index(index)

    def scroll_into_view(self, locator):
        """Scroll until element is visible."""
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def hover(self, locator):
        """Hover over element."""
        from selenium.webdriver import ActionChains
        element = self.find(locator)
        ActionChains(self.driver).move_to_element(element).perform()

    def wait_for_url_contains(self, text):
        """Wait until URL contains some text."""
        return self.wait.until(EC.url_contains(text))

    def get_title(self):
        """Return page title."""
        return self.driver.title
