from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

def detect_case(text):
    if text.isupper():
        return "UPPER"
    elif text.islower():
        return "lower"
    elif text.istitle():
        return "Title"
    else:
        return "Mixed"

# --- Setup Headless Chrome ---
chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

service = Service("chromedriver.exe")
driver = webdriver.Chrome(service=service, options=chrome_options)

driver.get("https://rydr-web.miicon.net")
time.sleep(5)

# --- Scroll to FAQ Section Initially ---
driver.execute_script("window.scrollTo(0, document.body.scrollHeight * 0.8);")
time.sleep(3)

# --- Locate FAQ Items ---
faq_items = driver.find_elements(By.XPATH, "//div[contains(@class, 'MuiAccordion-root')]")
print(f"🔍 Found {len(faq_items)} FAQ items.\n")

# --- Loop Through FAQs with Stronger Scroll & Wait ---
for idx, item in enumerate(faq_items):
    try:
        # Scroll to item directly before doing anything
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", item)
        time.sleep(1)

        # Get question header
        header = item.find_element(By.XPATH, ".//div[contains(@class, 'MuiAccordionSummary-root')]")
        question_text = item.text.split("\n")[0].strip()
        question_case = detect_case(question_text)

        # Try clicking the FAQ
        driver.execute_script("arguments[0].click();", header)
        time.sleep(1.5)

        # Try to get answer content (may need to wait a moment longer)
        answer_elem = item.find_element(By.XPATH, ".//div[contains(@class, 'MuiAccordionDetails-root')]")
        answer_text = answer_elem.text.strip()
        answer_case = detect_case(answer_text)

        print(f" FAQ {idx+1}")
        print(f"   Q: {question_text}  → [{question_case}]")
        print(f"   A: {answer_text[:100]}{'...' if len(answer_text) > 100 else ''}  → [{answer_case}]\n")

    except Exception as e:
        print(f" FAQ {idx+1} Failed: {e}")

driver.quit()
