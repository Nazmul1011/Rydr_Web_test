# click.py
"""
This script tests clickable buttons on the homepage.
- Clicks buttons like "Join Now", "Learn More", etc.
- Checks casing consistency (UPPER, lower, Mixed) among buttons.
- Can be reused by changing button labels and target URL.
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#  Change if testing a different website
BASE_URL = os.environ.get("BASE_URL", "https://rydr-web.miicon.net")

# 🔧 Customize button labels here (must match visible text)
button_labels = ["Join Now", "Learn More", "Book a Ride", "Know More"]

# Setup Chrome in headless mode
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(service=Service("chromedriver.exe"), options=options)

print(f" Opening: {BASE_URL}")
driver.get(BASE_URL)
time.sleep(5)

# --- Click Button by Text ---
def click_button_by_text(text):
    try:
        xpath = f"//button[contains(translate(normalize-space(text()), 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), '{text.upper()}')]"
        btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, xpath)))
        driver.execute_script("arguments[0].scrollIntoView(true);", btn)
        time.sleep(0.5)
        driver.execute_script("arguments[0].click();", btn)
        print(f" Clicked: {text}")
    except Exception as e:
        print(f" Could not click '{text}':", e)

# --- Case Consistency Checker ---
def check_case_consistency(texts):
    def get_case(t):
        if t.isupper():
            return "UPPER"
        elif t.islower():
            return "lower"
        elif t.istitle():
            return "Title"
        else:
            return "Mixed"
    patterns = [get_case(t) for t in texts if t.strip()]
    all_same = all(p == patterns[0] for p in patterns)
    return all_same, list(zip(texts, patterns))

#  Click All Buttons
for label in button_labels:
    click_button_by_text(label)
    time.sleep(1)

#  Check casing consistency
all_buttons = driver.find_elements(By.TAG_NAME, "button")
visible_texts = [b.text.strip() for b in all_buttons if b.is_displayed() and b.text.strip()]
is_consistent, pattern_list = check_case_consistency(visible_texts)

print("\n🔍 Button Casing Styles:")
for text, style in pattern_list:
    print(f" - '{text}' → {style}")

if is_consistent:
    print("\n All buttons have consistent casing.")
else:
    print("\n Case inconsistency detected among buttons!")

driver.quit()
print(" click.py test complete.\n")
