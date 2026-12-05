
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # 1. Wait for Enable After button
    button1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    button1.click()

    print("Enable After button clicked.")

    # 2. Wait for Color Change button
    button2 = wait.until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    button2.click()

    print("Color Change button clicked.")

    # 3. Wait for Visible After button
    button3 = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    button3.click()

    print("Visible After button clicked.")

    print("All dynamic buttons interacted successfully.")

finally:
    driver.quit()
