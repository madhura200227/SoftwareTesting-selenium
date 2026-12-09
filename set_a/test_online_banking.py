from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://practicetestautomation.com/practice-test-login/")

driver.find_element(By.ID, "username").send_keys("student")
driver.find_element(By.ID, "password").send_keys("Password123")
driver.find_element(By.ID, "submit").click()

if "logged-in-successfully" in driver.current_url:
    print("Login -> PASS")
else:
    print("Login -> FAIL")

driver.find_element(By.LINK_TEXT, "Log out").click()

if "practice-test-login" in driver.current_url:
    print("Logout -> PASS")
else:
    print("Logout -> FAIL")

driver.quit()
