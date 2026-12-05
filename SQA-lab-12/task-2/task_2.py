
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    # Implicit Wait
    driver.implicitly_wait(10)

    start_time = time.time()

    button1 = driver.find_element(By.ID, "enableAfter")

    implicit_time = time.time() - start_time

    print("Implicit Wait button:", button1.text)
    print("Implicit Wait time:", round(implicit_time, 2), "seconds")

    # Navigate again to reset the dynamic page
    driver.get("https://demoqa.com/dynamic-properties")

    # Explicit Wait
    start_time = time.time()

    wait = WebDriverWait(driver, 15)

    button2 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    explicit_time = time.time() - start_time

    print("Explicit Wait button:", button2.text)
    print("Explicit Wait time:", round(explicit_time, 2), "seconds")

finally:
    driver.quit()
