
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()

try:
    # Open Google
    driver.get("https://www.google.com")
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    print("Google opened successfully!")

    # Locate search field
    search = wait.until(
        EC.element_to_be_clickable((By.NAME, "q"))
    )

    print("Search field found!")

    # Type first search query
    search.send_keys("Selenium WebDriver tutorial")
    print("First query entered!")

    # Clear existing text
    search.clear()
    print("Search field cleared!")

    # Enter second search query
    search.send_keys("Software Quality Engineering")
    print("Second query entered!")

    # Press Enter
    search.send_keys(Keys.RETURN)

    # Wait until Google search URL contains the query
    wait.until(
        EC.url_contains("search?q=")
    )

    print("\nSearch submitted successfully!")

    # Print current page title
    print("Results page title:", driver.title)

    print("\nExample 1 completed successfully!")

except Exception as e:
    print("Error:", e)

finally:
    driver.quit()
    print("Browser closed.")
