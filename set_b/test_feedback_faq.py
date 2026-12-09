from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    page_path = Path(__file__).resolve().parent.parent / "pages" / "feedback.html"
    driver.get(page_path.as_uri())

    # Navigate to 'View FAQ' section
    driver.find_element(By.ID, "view-faq-btn").click()

    faq_section = driver.find_element(By.ID, "faq-section")
    assert faq_section.is_displayed(), "FAQ section is not displayed"
    assert "Frequently Asked Questions" in faq_section.text
    assert "Who can submit feedback?" in faq_section.text

    print("PASS: FAQ section and content displayed correctly!")
    print("Set B - Q1(b) Passed!")
finally:
    driver.quit()
