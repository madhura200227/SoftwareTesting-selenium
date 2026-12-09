from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://demoqa.com/automation-practice-form")

driver.find_element(By.ID, "firstName").send_keys("Anish")
driver.find_element(By.ID, "lastName").send_keys("Mogam")
driver.find_element(By.ID, "userEmail").send_keys("anish@example.com")
driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
driver.find_element(By.ID, "userNumber").send_keys("9876543210")

btn = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].click();", btn)

msg = driver.find_element(By.ID, "example-modal-sizes-title-lg").text
if "Thanks for submitting" in msg:
    print("Form Submit -> PASS")
else:
    print("Form Submit -> FAIL")

driver.quit()
