import os
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("file:///" + os.path.abspath("pages/library.html"))

driver.find_element(By.ID, "borrow-book-1").click()
msg = driver.find_element(By.ID, "borrow-msg").text
print("Borrow Book ->", "PASS" if "borrowed" in msg.lower() else "FAIL")

driver.quit()
