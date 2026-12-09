from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("data:text/html,<button id='About'>About</button><button id='Courses'>Courses</button><button id='Admission'>Admission</button><button id='Contact'>Contact</button>")

for name in ["About", "Courses", "Admission", "Contact"]:
    btn = driver.find_element(By.ID, name)
    if btn.is_displayed():
        print(name, "button -> PASS")
    else:
        print(name, "button -> FAIL")

driver.quit()
