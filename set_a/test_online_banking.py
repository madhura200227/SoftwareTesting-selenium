from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://practicetestautomation.com/practice-test-login/")

driver.find_element(By.ID, "username").send_keys("student")
driver.find_element(By.ID, "password").send_keys("Password123")
driver.find_element(By.ID, "submit").click()
print("Login ->", "PASS" if "logged-in-successfully" in driver.current_url else "FAIL")

driver.find_element(By.LINK_TEXT, "Log out").click()
print("Logout ->", "PASS" if "practice-test-login" in driver.current_url else "FAIL")

driver.quit()
