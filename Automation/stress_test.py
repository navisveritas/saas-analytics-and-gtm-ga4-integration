import time
import random
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# --- SETTINGS ---
URL = "http://localhost:8888"
TOTAL_SESSIONS = 30  # 30 is plenty for a beautiful chart
# ----------------

def run_simulation(i):
    driver = None
    try:
        print(f"--- Starting Session {i} ---")
        options = webdriver.ChromeOptions()
        # We are NOT using headless because your site likes the visible window
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        
        driver.get(URL)
        time.sleep(6) # Extra time for GTM to breathe
        
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # EXACT text matching from your screenshots
        actions = ["Start Free Trial", "Choose Pro", "Send Request", "Browse"]
        choice = random.choice(actions)

        if choice != "Browse":
            element = driver.find_element(By.XPATH, f"//*[text()='{choice}']")
            # The "Double Tap": Standard click then JS click as backup
            try:
                element.click()
            except:
                driver.execute_script("arguments[0].click();", element)
            print(f"SUCCESS: Triggered {choice}")
        else:
            print("ACTION: Just browsing")

        time.sleep(5) # CRITICAL: Wait for GA4 to send the data

    except Exception as e:
        print(f"FAILED: Session {i} had an issue.")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    for i in range(1, TOTAL_SESSIONS + 1):
        run_simulation(i)
        # Every 5 sessions, wait a bit longer to let your RAM recover
        if i % 5 == 0:
            print("--- Cooling down RAM for 10 seconds... ---")
            time.sleep(10)