import pytest
import json
import configparser
from pages.Login_Admin_Page import LoginAdminPage


class Test_E2E_Add_Product:
    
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
    
    def test_e2e_add_product_complete_flow(self, setup):
        """Single E2E test: Login -> Navigate -> Add Product -> Verify"""
        test_data = self.load_test_data()
        product_data = self.load_product_data()
        config = self.load_config()
        base_url = config.get('ENVIRONMENT', 'base_url')
        product_name = product_data['product_name']
        
        # Step 1: Login
        setup.get(base_url)
        login_page = LoginAdminPage(setup)
        dashboard = login_page.login(test_data['admin_email'], test_data['password'])
        
        # Step 2: Navigate to products and add new product
        product_page = dashboard.open_products()
        import time
        time.sleep(2)
        add_product_page = product_page.click_add_new_product()
        assert add_product_page.is_add_product_page_loaded(), "Add product page not loaded"
        
        # Step 3: Create product with all data
        product_page = add_product_page.create_product(product_data)
        time.sleep(2)
        # Step 4: Verify product was added successfully
        product_page.search_product(product_name)
        time.sleep(2)

        assert product_page.is_product_found_in_results(product_name), f"E2E Test Failed: Product '{product_name}' not found"