import os
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("file:///" + os.path.abspath("pages/college.html"))

for name in ["About", "Courses", "Admission", "Contact"]:
    btn = driver.find_element(By.XPATH, f"//button[text()='{name}']")
    print(name, "->", "PASS" if btn.is_displayed() else "FAIL")

driver.quit()
