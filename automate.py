# automate.py
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def order_item_on_amazon(item_name):
    print(f"🛒 AUTOMATION STARTED: Going to Amazon for '{item_name}'...")
    
    # Setup Chrome to look less like a bot
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized") # Open full screen
    options.add_argument("--disable-blink-features=AutomationControlled") 
    
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10) # Wait up to 10 seconds for elements

    try:
        # 1. Go to Amazon
        driver.get("https://www.amazon.in")
        
        # 2. Search
        search_box = wait.until(EC.presence_of_element_located((By.ID, "twotabsearchtextbox")))
        search_box.clear()
        search_box.send_keys(item_name + Keys.RETURN)
        time.sleep(2) # Short pause to let results render

        # 3. Click the first valid product result
        # This XPATH looks for the first Title Link inside a search result container
        print(f"   -> Searching for product link...")
        first_product = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "(//div[contains(@class, 's-search-result')]//h2/a)[1]")
        ))
        first_product.click()
        
        # 4. Handle Tab Switch
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(2)

        # 5. Add to Cart
        print("   -> Attempting to Add to Cart...")
        try:
            # Try the standard button
            add_btn = driver.find_element(By.ID, "add-to-cart-button")
            add_btn.click()
        except:
            # Try the secondary button (sometimes appears for different sellers)
            add_btn = driver.find_element(By.NAME, "submit.add-to-cart")
            add_btn.click()
            
        print(f"✅ SUCCESS: '{item_name}' added to Amazon Cart!")
        
        # Keep browser open for 10 seconds so you can see it working
        time.sleep(10) 

    except Exception as e:
        print(f"❌ AUTOMATION ERROR: {e}")
        print("   (Tip: Amazon might be showing a CAPTCHA. If so, try running again.)")
    
    finally:
        driver.quit()