from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    page_path = Path(__file__).resolve().parent.parent / "pages" / "college.html"
    driver.get(page_path.as_uri())

    buttons = ["About", "Courses", "Admission", "Contact"]
    for name in buttons:
        btn = driver.find_element(By.XPATH, f"//button[text()='{name}']")
        assert btn.is_displayed(), f"{name} button is not visible"
        assert btn.is_enabled(), f"{name} button is not enabled"
        print(f"PASS: '{name}' button is available and clickable")

    print("Set A - Q1 Passed: All College Information System buttons validated!")
finally:
    driver.quit()
