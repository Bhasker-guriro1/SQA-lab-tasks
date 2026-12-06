
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()

try:
    # Open Selenium demo webpage
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    print("Website opened successfully!")

    # 1. Absolute XPath (fragile - avoid)
    print("\n1. Absolute XPath:")
    print("/html/body/div[1]/form/input")

    # 2. Relative XPath
    elem = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, '//input[@name="my-text"]')
        )
    )

    print("\n2. Relative XPath:")
    print("Element found:", elem.get_attribute("name"))

    # 3. XPath with text()
    link = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, '//h1[text()="Web form"]')
        )
    )

    print("\n3. XPath with text():")
    print("Element text:", link.text)

    # 4. XPath with contains()
    link2 = driver.find_element(
        By.XPATH, '//h1[contains(text(),"Web")]'
    )

    print("\n4. XPath with contains():")
    print("Element text:", link2.text)

    # 5. XPath - Parent-Child
    child = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, '//form[@method="get"]//input[@name="my-text"]')
        )
    )

    print("\n5. Parent-Child XPath:")
    print("Child element found:", child.get_attribute("name"))

    print("\nExample 2 completed successfully!")

except Exception as e:
    print("\nError:", e)

finally:
    driver.quit()
    print("\nBrowser closed.")

