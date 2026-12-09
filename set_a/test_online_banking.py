from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    page_path = Path(__file__).resolve().parent.parent / "pages" / "banking.html"
    driver.get(page_path.as_uri())

    # Step 1: Login to Online Banking
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("bank123")
    driver.find_element(By.ID, "login-btn").click()

    welcome = driver.find_element(By.ID, "welcome-msg")
    assert welcome.is_displayed()
    assert "Welcome, student!" in welcome.text
    print("PASS: Login successful ->", welcome.text)

    # Step 2: Securely Logout
    driver.find_element(By.ID, "logout-btn").click()

    status = driver.find_element(By.ID, "status-msg")
    login_btn = driver.find_element(By.ID, "login-btn")
    assert login_btn.is_displayed()
    assert "securely logged out" in status.text.lower()
    print("PASS: Logout successful ->", status.text)
    print("Set A - Q2 Passed: Online Banking login and logout verified!")
finally:
    driver.quit()
