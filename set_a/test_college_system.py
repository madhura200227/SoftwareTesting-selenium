from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("data:text/html,<button>About</button><button>Courses</button><button>Admission</button><button>Contact</button>")

for name in ["About", "Courses", "Admission", "Contact"]:
    btn = driver.find_element(By.XPATH, f"//button[text()='{name}']")
    if btn.is_displayed():
        print(name, "button -> PASS")
    else:
        print(name, "button -> FAIL")

driver.quit()
