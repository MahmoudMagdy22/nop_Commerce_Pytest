import pytest
import json
import configparser
from pages.Login_Admin_Page import LoginAdminPage
from pages.Dashboard_Page import DashboardPage
from pages.Product_Page import ProductPage
from pages.Add_Product_Page import AddProductPage


class Test_Add_Product:
    
    def load_test_data(self):
        with open('test_data/admin_login_data.json', 'r') as file:
            return json.load(file)
    
    def load_product_data(self):
        with open('test_data/product_data.json', 'r') as file:
            return json.load(file)
    
    def load_config(self):
        config = configparser.ConfigParser()
        config.read('configurations/config.ini')
        return config
    
    def test_add_new_product(self, setup):
        """Test complete flow: login, add product, search and verify."""
        test_data = self.load_test_data()
        product_data = self.load_product_data()
        config = self.load_config()
        base_url = config.get('ENVIRONMENT', 'base_url')
        product_name = product_data['product_name']
        
        # Navigate to login page and login
        setup.get(base_url)
        login_page = LoginAdminPage(setup)
        dashboard = login_page.login(test_data['admin_email'], test_data['password'])
        
        # Navigate to products page
        product_page = dashboard.open_products()
        
        # Allow time for page to load
        import time
        time.sleep(2)
        
        # Click add new product
        add_product_page = product_page.click_add_new_product()
        
        # Verify add product page is loaded
        assert add_product_page.is_add_product_page_loaded(), "Add product page not loaded"
        
        # Add complete product information and save (returns to product page)
        product_page = add_product_page.create_product(product_data)
        
        # Allow time for redirect
        time.sleep(2)
        
        # Search for the newly added product
        product_page.search_product(product_name)
        
        # Allow time for search results
        time.sleep(2)
        
        # Verify product appears in search results
        assert product_page.is_product_found_in_results(product_name), f"Product '{product_name}' not found in search results"