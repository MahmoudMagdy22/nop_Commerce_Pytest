# Page Object Model class for Product Page
# Contains locators and actions specific to the product management functionality

import configparser
from selenium.webdriver.common.by import By
from pages.Base_Page import BasePage


class ProductPage(BasePage):
    
    # Constructor method to initialize the page object with WebDriver instance
    def __init__(self, driver):
        # Read configuration for explicit wait timeout
        config = configparser.ConfigParser()
        config.read('configurations/config.ini')
        explicit_wait = config.getint('TIMEOUTS', 'explicit_wait')
        
        # Initialize parent class with driver and timeout
        super().__init__(driver, explicit_wait)
        
        # Locators for product page elements
        self.add_new_button = (By.CSS_SELECTOR, "a[class='btn btn-primary']")
        self.product_title = (By.XPATH, "//h1[contains(text(),'Products')]")
        self.search_box = (By.ID, "SearchProductName")
        self.search_button = (By.ID, "search-products")


    def is_product_page_loaded(self):
        """Verify product page is loaded by checking title visibility."""
        return self.is_visible(self.product_title)
    
    def get_product_page_title(self):
        """Get the product page title text."""
        return self.get_text(self.product_title)
    
    def click_add_new_product(self):
        """Click add new product button and return AddProductPage instance."""
        self.click(self.add_new_button)
        from pages.Add_Product_Page import AddProductPage
        return AddProductPage(self.driver)
    
    def search_product(self, product_name):
        """Search for a product by name."""
        self.type(self.search_box, product_name)
        self.click(self.search_button)
        return self
    
    def is_product_found_in_results(self, product_name):
        """Check if product appears in search results."""
        product_result = (By.XPATH, f"//td[contains(text(),'{product_name}')]")
        return self.is_visible(product_result)