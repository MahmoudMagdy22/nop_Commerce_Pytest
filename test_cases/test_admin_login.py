import pytest
import json
import configparser
from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.Login_Admin_Page import LoginAdminPage

class Test_admin_login:
    
    def load_test_data(self):
        with open('test_data/admin_login_data.json', 'r') as file:
            return json.load(file)
    
    def load_config(self):
        config = configparser.ConfigParser()
        config.read('configurations/config.ini')
        return config

    def test_admin_login(self, setup):
        test_data = self.load_test_data()
        config = self.load_config()
        base_url = config.get('ENVIRONMENT', 'base_url')
        
        self.driver = setup
        self.driver.get(base_url)
        
        # Assert that we are on the correct URL
        assert self.driver.current_url == base_url, "URL is not matching"

        self.login_obj = LoginAdminPage(self.driver)
        # Use the enhanced login flow that returns dashboard page
        dashboard = self.login_obj.login(test_data['admin_email'], test_data['password'])
        
        # Verify we're on dashboard page
        assert test_data['expected_dashboard_title'] in self.driver.title
        assert dashboard.is_dashboard_loaded(), "Dashboard page not loaded properly"
        self.driver.save_screenshot(".\\screen_shots\\test_login_admin.png")



