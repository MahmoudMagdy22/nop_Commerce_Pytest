# Page Object Model class for Admin Login Page
# Contains locators and actions specific to the admin login functionality

import configparser
from selenium.webdriver.common.by import By
from pages.Base_Page import BasePage


class LoginAdminPage(BasePage):
    
    # Constructor method to initialize the page object with WebDriver instance
    def __init__(self, driver):
        # Read configuration for explicit wait timeout
        config = configparser.ConfigParser()
        config.read('configurations/config.ini')
        explicit_wait = config.getint('TIMEOUTS', 'explicit_wait')
        
        # Initialize parent class with driver and timeout
        super().__init__(driver, explicit_wait)
        
        # Locators using By tuples for better performance
        self.username_field = (By.ID, 'Email')
        self.password_field = (By.ID, 'Password')
        self.login_button = (By.XPATH, "//button[@type='submit']")

    def set_username(self, username):
        # Enter the provided username using BasePage method
        self.type(self.username_field, username)
        return self

    def set_password(self, password):
        # Enter password using BasePage method
        self.type(self.password_field, password)
        return self

    def click_login(self):
        # Click login button using BasePage method
        self.click(self.login_button)
        # Wait for dashboard page to load and return DashboardPage instance
        self.wait_for_url_contains('admin')
        from pages.Dashboard_Page import DashboardPage
        dashboard = DashboardPage(self.driver)
        # Verify dashboard is loaded before returning
        dashboard.is_dashboard_loaded()
        return dashboard
    
    def login(self, username, password):
        """Complete login flow and return dashboard page."""
        return self.set_username(username).set_password(password).click_login()