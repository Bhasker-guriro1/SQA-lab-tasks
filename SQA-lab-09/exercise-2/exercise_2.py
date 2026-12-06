
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

try:
    # Open checkbox page
    driver.get("https://demoqa.com/checkbox")
    driver.maximize_window()

    print("Checkbox page opened successfully!")

    # Wait until the checkbox tree is visible
    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "rct-title")
        )
    )

    # Find and click the expand button for Home
    expand = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(@class,'rct-collapse-btn')]")
        )
    )
    expand.click()

    print("Checkbox tree expanded successfully!")

    # Find the Home checkbox label and click it
    home_checkbox = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//label[@for='tree-node-home']")
        )
    )
    home_checkbox.click()

    print("Home checkbox clicked!")

    # Verify checkbox selection
    checkbox = driver.find_element(By.ID, "tree-node-home")

    if checkbox.is_selected():
        print("Home checkbox is selected.")
    else:
        print("Home checkbox is not selected.")

except TimeoutException:
    print("Error: The required element was not found within 20 seconds.")

except Exception as e:
    print("An error occurred:", e)

finally:
    driver.quit()
    print("Browser closed.")
