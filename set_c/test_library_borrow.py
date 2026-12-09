from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("data:text/html,<button id='borrow' onclick=\"msg.innerText='Book Borrowed'\">Borrow Book</button><p id='msg'></p>")

driver.find_element(By.ID, "borrow").click()
msg = driver.find_element(By.ID, "msg").text

if "borrowed" in msg.lower():
    print("Borrow Book -> PASS")
else:
    print("Borrow Book -> FAIL")

driver.quit()
