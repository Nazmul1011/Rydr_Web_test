# footer.py
"""
This script tests all footer links to:
- Scroll to footer
- Click each link
- Detect if it leads to a 404 error
- Return to homepage and repeat

 Just update the BASE_URL and footer_texts for reuse on any site.
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

#  Website to test (can be overridden by environment variable)
BASE_URL = os.environ.get("BASE_URL", "https://rydr-web.miicon.net")

#  Footer links to test — manually entered (customize for your site)
footer_texts = [
    "About us",
    "Join now",
    "Business",
    "How it works",
    "Terms & Conditions",
    "Trust & Safety",
    "Privacy Policy",
    "Sign up to drive",
    "New driver guide",
    "Earnings",
    "Rydr Rewards",
    "Help centre",
    "Contact us",
    "Report",
    "Lost or Found"
]

# Setup Chrome headless
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(service=Service("chromedriver.exe"), options=options)

# Helper: Scroll to bottom of the page
def scroll_to_footer():
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

# Helper: Detect 404 or Not Found error
def is_404_error():
    try:
        title = driver.title.lower()
        body_text = driver.find_element(By.TAG_NAME, "body").text.lower()
        return "404" in title or "not found" in title or "page not available" in body_text
    except:
        return False

print(f"\n Visiting: {BASE_URL}\n")

# Test each footer link
for index, text in enumerate(footer_texts, start=1):
    try:
        driver.get(BASE_URL)
        time.sleep(2)
        scroll_to_footer()

        link = driver.find_element(By.LINK_TEXT, text)
        driver.execute_script("arguments[0].scrollIntoView(true);", link)
        time.sleep(1)
        link.click()
        time.sleep(2)

        if is_404_error():
            print(f" 404 Error: '{text}'")
        else:
            print(f" Clicked and page OK: '{text}'")

    except Exception as e:
        print(f" Could not click [{index}] '{text}':", e)

print("\n footer.py test complete.\n")
driver.quit()
