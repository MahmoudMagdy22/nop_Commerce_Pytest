# Page Object Model class for Admin Dashboard Page
# Contains locators and actions specific to the admin dashboard functionality

import configparser
from selenium.webdriver.common.by import By
from pages.Base_Page import BasePage


class DashboardPage(BasePage):
    
    # Constructor method to initialize the page object with WebDriver instance
    def __init__(self, driver):
        # Read configuration for explicit wait timeout
        config = configparser.ConfigParser()
        config.read('configurations/config.ini')
        explicit_wait = config.getint('TIMEOUTS', 'explicit_wait')
        
        # Initialize parent class with driver and timeout
        super().__init__(driver, explicit_wait)
        
        # Locators using optimized selectors
        self.board_menu = (By.CSS_SELECTOR, "i.fa.fa-bars")
        self.catalog_menu = (By.XPATH, "//span[contains(text(),'Catalog')] | //a[contains(text(),'Catalog')] | //*[normalize-space()='Catalog']")
        self.products_link = (By.XPATH, "//a[text()='Products']")
        self.dashboard_title = (By.XPATH, "//h1[normalize-space()='Dashboard']")
        self.logout_link = (By.XPATH, "//a[contains(@href,'logout')]")

    def is_dashboard_loaded(self):
        """Verify dashboard page is loaded by checking title visibility."""
        return self.is_visible(self.dashboard_title)
    
    def get_dashboard_title(self):
        """Get the dashboard page title text."""
        return self.get_text(self.dashboard_title)

    def open_board_menu(self):
        """Open the navigation board menu."""
        self.click(self.board_menu)
        return self
    
    def open_catalog_menu(self):
        """Open the catalog submenu."""
        self.click(self.catalog_menu)
        return self
    
    def click_products_link(self):
        """Click on products link."""
        self.click(self.products_link)
        return self

    def open_products(self):
        """Navigate to products page through menu chain and return ProductPage instance."""
        try:
            self.open_catalog_menu()
            self.click_products_link()
        except Exception:
            # Try direct navigation if menu navigation fails
            direct_products_link = (By.XPATH, "//a[contains(@href,'Product/List')] | //a[contains(text(),'Products')]")
            self.click(direct_products_link)
        
        # Return ProductPage instance
        from pages.Product_Page import ProductPage
        return ProductPage(self.driver)
    
    def logout(self):
        """Logout from the dashboard."""
        self.click(self.logout_link)
        return self

