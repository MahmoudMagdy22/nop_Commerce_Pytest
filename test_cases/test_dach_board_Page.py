import pytest
import json
import configparser
from pages.Login_Admin_Page import LoginAdminPage
from pages.Dashboard_Page import DashboardPage


class Test_Dashboard:
    
    def load_test_data(self):
        with open('test_data/admin_login_data.json', 'r') as file:
            return json.load(file)
    
    def load_config(self):
        config = configparser.ConfigParser()
        config.read('configurations/config.ini')
        return config
    
    def test_login_and_access_products(self, setup):
        """Test complete flow: login and navigate to products page."""
        test_data = self.load_test_data()
        config = self.load_config()
        base_url = config.get('ENVIRONMENT', 'base_url')
        
        # Navigate to login page
        setup.get(base_url)
        
        # Login and get dashboard
        login_page = LoginAdminPage(setup)
        dashboard = login_page.login(test_data['admin_email'], test_data['password'])
        
        # Verify dashboard is loaded
        assert dashboard.is_dashboard_loaded(), "Dashboard page not loaded"
        
        # Navigate to products page
        dashboard.open_products()
        
        # Allow time for page to load
        import time
        time.sleep(2)
        
        # Verify products page is opened
        assert "Products" in setup.title, "Products page did not open"