import pytest
import configparser
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

@pytest.fixture(scope="class")
def setup():
    # Read configuration
    config = configparser.ConfigParser()
    config.read('configurations/config.ini')
    
    browser = config.get('ENVIRONMENT', 'browser')
    implicit_wait = config.getint('TIMEOUTS', 'implicit_wait')
    
    # Set up the WebDriver instance based on config
    if browser.lower() == 'chrome':
        driver = webdriver.Chrome()
    elif browser.lower() == 'firefox':
        driver = webdriver.Firefox()
    else:
        driver = webdriver.Chrome()  # default
    
    driver.maximize_window()
    driver.implicitly_wait(implicit_wait)
    yield driver
    # Teardown - close the driver after tests complete
    driver.quit()