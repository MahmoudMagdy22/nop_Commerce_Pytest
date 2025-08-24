# Page Object Model class for Add Product Page
# Contains locators and actions specific to adding new products

import configparser
from selenium.webdriver.common.by import By
from pages.Base_Page import BasePage


class AddProductPage(BasePage):
    
    # Constructor method to initialize the page object with WebDriver instance
    def __init__(self, driver):
        # Read configuration for explicit wait timeout
        config = configparser.ConfigParser()
        config.read('configurations/config.ini')
        explicit_wait = config.getint('TIMEOUTS', 'explicit_wait')
        
        # Initialize parent class with driver and timeout
        super().__init__(driver, explicit_wait)
        
        # Product Info card locators
        self.product_name = (By.ID, "Name")
        self.sku = (By.ID, "Sku")
        self.short_description = (By.ID, "ShortDescription")
        self.full_description = (By.XPATH, "//iframe[@id='FullDescription_ifr'] | //textarea[@id='FullDescription']")
        self.meta_keywords = (By.ID, "MetaKeywords")
        self.meta_description = (By.ID, "MetaDescription")
        self.published_checkbox = (By.ID, "Published")
        
        # Prices card locators
        self.price = (By.ID, "Price")
        self.old_price = (By.ID, "OldPrice")
        
        # Shipping card locators
        self.weight = (By.ID, "Weight")
        self.length = (By.ID, "Length")
        self.width = (By.ID, "Width")
        self.height = (By.ID, "Height")
        
        # Action buttons
        self.save_button = (By.XPATH, "//button[@name='save'] | //input[@name='save'] | //button[contains(text(),'Save')]")
        self.save_and_continue_button = (By.XPATH, "//button[@name='save-continue'] | //input[@name='save-continue']")
        
        # Page elements
        self.page_title = (By.XPATH, "//h1[contains(text(),'Add')] | //div[@class='content-header']//h1")
        self.success_alert = (By.CSS_SELECTOR, "div.alert-success, .alert.alert-success")

    def is_add_product_page_loaded(self):
        """Verify add product page is loaded."""
        return self.is_visible(self.page_title)
    
    def expand_card_if_collapsed(self, toggle_locator):
        """Expand card section if it's collapsed."""
        try:
            if self.is_visible(toggle_locator):
                icon = self.find(toggle_locator)
                if "fa-plus" in icon.get_attribute("class"):
                    self.click(toggle_locator)
        except Exception:
            pass  # Card might already be expanded
    
    def fill_product_info(self, product_data):
        """Fill product information fields."""
        self.type(self.product_name, product_data['product_name'])
        if 'sku' in product_data:
            self.type(self.sku, product_data['sku'])
        if 'short_description' in product_data:
            self.type(self.short_description, product_data['short_description'])
        if 'meta_keywords' in product_data:
            self.type(self.meta_keywords, product_data['meta_keywords'])
        if 'meta_description' in product_data:
            self.type(self.meta_description, product_data['meta_description'])
        return self
    
    def fill_prices(self, product_data):
        """Fill price information fields."""
        if 'price' in product_data:
            self.type(self.price, product_data['price'])
        if 'old_price' in product_data:
            self.type(self.old_price, product_data['old_price'])
        return self
    
    def fill_shipping_info(self, product_data):
        """Fill shipping information fields."""
        if 'weight' in product_data:
            self.type(self.weight, product_data['weight'])
        if 'length' in product_data:
            self.type(self.length, product_data['length'])
        if 'width' in product_data:
            self.type(self.width, product_data['width'])
        if 'height' in product_data:
            self.type(self.height, product_data['height'])
        return self
    
    def save_product(self):
        """Save the product and return to product list."""
        # Scroll to top of page to ensure save button is visible
        self.driver.execute_script("window.scrollTo(0, 0);")
        import time
        time.sleep(1)  # Allow time for scroll
        self.click(self.save_button)
        from pages.Product_Page import ProductPage
        return ProductPage(self.driver)
    
    def save_and_continue_editing(self):
        """Save product and continue editing."""
        self.click(self.save_and_continue_button)
        return self
    
    def get_success_message(self):
        """Get success message after saving product."""
        return self.get_text(self.success_alert)
    
    def create_product(self, product_data):
        """Complete product creation flow with all important data."""
        # Fill product name (required)
        self.type(self.product_name, product_data['product_name'])
        
        # Fill SKU if provided
        if 'sku' in product_data and product_data['sku']:
            self.type(self.sku, product_data['sku'])
        
        # Fill short description if provided
        if 'short_description' in product_data and product_data['short_description']:
            self.type(self.short_description, product_data['short_description'])
        
        # Fill price information
        if 'price' in product_data and product_data['price']:
            self.type(self.price, product_data['price'])
        
        if 'old_price' in product_data and product_data['old_price']:
            self.type(self.old_price, product_data['old_price'])
        
        # After adding prices, scroll up to make save button visible
        self.driver.execute_script("window.scrollTo(0, 0);")
        import time
        time.sleep(1)
        
        # Fill meta information
        if 'meta_keywords' in product_data and product_data['meta_keywords']:
            self.type(self.meta_keywords, product_data['meta_keywords'])
        
        if 'meta_description' in product_data and product_data['meta_description']:
            self.type(self.meta_description, product_data['meta_description'])
        
        # Fill shipping information
        if 'weight' in product_data and product_data['weight']:
            self.type(self.weight, product_data['weight'])
        
        # Ensure we're at top before saving
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)
        
        return self.save_product()
    
    def create_simple_product(self, product_name):
        """Create product with just name and save."""
        self.type(self.product_name, product_name)
        return self.save_product()