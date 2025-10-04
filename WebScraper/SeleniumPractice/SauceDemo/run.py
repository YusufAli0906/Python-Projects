from page.SauceDemo import SauceDemo
import time


with SauceDemo(keep_alive=True) as bot:
    bot.load_first_page()
    bot.enter_login_information()
    
    time.sleep(1)
    bot.add_items_to_cart()
    
    bot.go_to_cart()
    time.sleep(1)
    
    bot.enter_checkout_information()
    
    time.sleep(15)