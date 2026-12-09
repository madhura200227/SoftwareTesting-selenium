from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
page_path = Path(__file__).resolve().parent.parent / "pages" / "college.html"
driver.get(page_path.as_uri())

buttons = ["About", "Courses", "Admission", "Contact"]
for name in buttons:
    btn = driver.find_element(By.XPATH, f"//button[text()='{name}']")
    print(f"{name} button found: {btn.text}")

driver.quit()
