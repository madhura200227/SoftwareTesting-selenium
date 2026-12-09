from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    page_path = Path(__file__).resolve().parent.parent / "pages" / "library.html"
    driver.get(page_path.as_uri())

    # Borrow the first book: Software Testing
    borrow_btn = driver.find_element(By.ID, "borrow-book-1")
    borrow_btn.click()

    status = driver.find_element(By.ID, "status-book-1")
    msg = driver.find_element(By.ID, "borrow-msg")

    assert status.text == "Borrowed", "Book status did not update to Borrowed"
    assert not borrow_btn.is_enabled(), "Borrow button should be disabled after borrowing"
    assert "borrowed successfully" in msg.text.lower()

    print("PASS:", msg.text)
    print("Set B - Q2(a) Passed: Borrow book functionality verified!")
finally:
    driver.quit()
