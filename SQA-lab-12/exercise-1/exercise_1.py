
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # Set implicit wait to 10 seconds
    driver.implicitly_wait(10)

    # Open DemoQA dynamic properties page
    driver.get("https://demoqa.com/dynamic-properties")

    # Locate dynamically enabled button
    btn = driver.find_element(By.ID, "enableAfter")

    # Print button text
    print("Button text:", btn.text)

    print("Element located successfully.")

finally:
    driver.quit()
