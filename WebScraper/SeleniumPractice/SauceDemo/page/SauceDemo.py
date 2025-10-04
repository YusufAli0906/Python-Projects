"""
Sauce Demo Scraper

A class-based products scraper for Swag Labs.
This module provides a SauceDemo class that scrapes products on the website, 
it adds products to the cart and saves them to both console output and a text file.

Features:
- Automatically logs in with correct username and password
- Adds products to the cart
- Automatically enters checkout information and displays the checkout summary to the user.

Class Methods:
    __init__(keep_alive=False) - Initializes itself to be an incognito browser that is detached.
    __exit__() - 
    load_first_page() - Loads the website, which is the login page
    enter_login_information() - Enters the user login information
    add_items_to_cart() - Adds all products to the cart
    go_to_cart() - Opens the cart page
    enter_checkout_information() - Enters the user checkout information (first and last name, zip code)
    loop_through_items() - Loops through a list of items, displays the name, description and price of each item
"""


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import page.constants as const 
import time

# This 'SauceDemo' class IS a chrome browser
# This class gets all Chrome's capabilities + my own custom methods
class SauceDemo(webdriver.Chrome):
    
    def __init__(self, keep_alive=False):
        options = Options()
        options.add_experimental_option('detach', True)
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        
        # Options to start a fresh chrome browser
        options.add_argument('--incognito') # Use incognito mode
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--no-sandbox')
        
        self.keep_alive = keep_alive
        
        super(SauceDemo, self).__init__(options=options)
        self.implicitly_wait(10)
        self.maximize_window()
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.quit()
        
    def load_first_page(self):
        self.get(const.BASE_URL)
        
    def enter_login_information(self):
        user_name_field = self.find_element(By.ID, "user-name")
        user_password_field = self.find_element(By.ID, "password")
        login_btn = self.find_element(By.CSS_SELECTOR, 'input[type="submit"][value="Login"]')

        user_name_field.send_keys(const.USER_NAME)
        user_password_field.send_keys(const.USER_PASSWORD)
        time.sleep(1)

        login_btn.click()
        
    def add_items_to_cart(self):
        # Find the container that holds all the items
        # Contains the list of inventory WebElement object items
        inventory_items = self.find_elements(By.CLASS_NAME, 'inventory_item')
        
        #print(inventory_item[0].get_property('innerHTML'))
        
        print("================================================")
        self.loop_through_items(inventory_items)
        print("================================================")
            
    def go_to_cart(self):
        # Find the cart button
        cart_btn = self.find_element(By.CSS_SELECTOR, 'a[class="shopping_cart_link"]')
        
        # Click it
        cart_btn.click()
        
        # Scroll down
        page = self.find_element(By.TAG_NAME, 'html')
        page.send_keys(Keys.PAGE_DOWN)
        
        time.sleep(2)
        
        # Click the checkout button
        check_btn = self.find_element(By.CSS_SELECTOR, 'button[id="checkout"]')
        check_btn.click()
        
    def enter_checkout_information(self):
        # Find the checkout information fields
        first_name_elem = self.find_element(By.CSS_SELECTOR, 'input[id="first-name"]')
        last_name_elem = self.find_element(By.CSS_SELECTOR, 'input[id="last-name"]')
        zip_code_elem = self.find_element(By.CSS_SELECTOR, 'input[id="postal-code"]')
        
        # Enter in user checkout information
        first_name_elem.send_keys(const.FIRST_NAME)
        last_name_elem.send_keys(const.LAST_NAME)
        zip_code_elem.send_keys(const.ZIP_CODE)
        
        print("\nSucessfully filled out information!")
        
        # Find continue button and click on it
        continue_btn = self.find_element(By.CSS_SELECTOR, 'input[id="continue"]')
        time.sleep(1)
        continue_btn.click()
        
        # Find the checkout labels
        payment_information = self.find_element(By.CSS_SELECTOR, 'div[data-test="payment-info-value"]').text
        shipping_information = self.find_element(By.CSS_SELECTOR, 'div[data-test="shipping-info-value"]').text
        shipping_information = self.find_element(By.CSS_SELECTOR, 'div[data-test="shipping-info-value"]').text
        subtotal_label = self.find_element(By.CSS_SELECTOR, 'div[data-test="subtotal-label"]').text
        tax_label = self.find_element(By.CSS_SELECTOR, 'div[data-test="tax-label"]').text
        total_label = self.find_element(By.CSS_SELECTOR, 'div[data-test="total-label"]').text
        
        # Display the overview section
        print(f'\n====Payment Information====\n{payment_information}')
        print(f'\n====Shipping Information====\n{shipping_information}')
        print(f'\n====Price Total====')
        print(f'Item total: {subtotal_label}')
        print(f'Tax: {tax_label}')
        print(f'Total: {total_label}')
        
        time.sleep(1)
        
        # Click the finish button
        finish_btn = self.find_element(By.CSS_SELECTOR, 'button[id="finish"]')
        finish_btn.click()
        
        # Find the sucess text
        header = self.find_element(By.CLASS_NAME, 'complete-header').text
        complete_text = self.find_element(By.CLASS_NAME, 'complete-text').text
        
        print(f'\n{header}\n{complete_text}')
        
    def loop_through_items(self, inventory_items):
        for i, item in enumerate(inventory_items):
            # Find add to cart btn
            button = item.find_element(By.CSS_SELECTOR, 'button.btn_inventory')
            
            # Find the name, description and price of each item
            inventory_item_name = item.find_element(By.CLASS_NAME, 'inventory_item_name').text
            inventory_item_description = item.find_element(By.CLASS_NAME, 'inventory_item_desc').text
            inventory_item_price = item.find_element(By.CLASS_NAME, 'inventory_item_price').text
            
            # Print each item
            print(f'\nItem #{i+1}:')
            print(f'Item name: {inventory_item_name}')
            print(f'Item description: {inventory_item_description}')
            print(f'Item price: {inventory_item_price}')
            
            # Click the add to card btn
            button.click()