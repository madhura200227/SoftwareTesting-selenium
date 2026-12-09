import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://sphere-community.vercel.app/")

for link in driver.find_elements(By.CSS_SELECTOR, "a[href*='faq']"):
    if link.is_displayed():
        link.click()
        break

time.sleep(2)
body = driver.find_element(By.TAG_NAME, "body").text.lower()

if "frequently asked questions" in body:
    print("FAQ -> PASS")
else:
    print("FAQ -> FAIL")

driver.quit()
