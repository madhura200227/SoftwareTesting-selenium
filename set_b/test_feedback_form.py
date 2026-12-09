from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    page_path = Path(__file__).resolve().parent.parent / "pages" / "feedback.html"
    driver.get(page_path.as_uri())

    # Fill out and submit the Feedback form
    driver.find_element(By.ID, "name").send_keys("Madhura")
    driver.find_element(By.ID, "email").send_keys("madhura@example.com")
    driver.find_element(By.ID, "comments").send_keys("Great portal and easy to use!")
    driver.find_element(By.ID, "submit-btn").click()

    thank_you = driver.find_element(By.ID, "thank-you-msg")
    assert thank_you.is_displayed(), "Thank You message is not displayed"
    assert "Thank You" in thank_you.text

    print("PASS: Confirmation displayed ->", thank_you.text)
    print("Set B - Q1(c) Passed!")
finally:
    driver.quit()
