
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 15)

driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

try:
    # 1. First Name and Last Name
    wait.until(EC.visibility_of_element_located(
        (By.ID, "firstName")
    )).send_keys("Bhasker")

    driver.find_element(By.ID, "lastName").send_keys("Guriro")

    # 2. Email
    driver.find_element(By.ID, "userEmail").send_keys(
        "Bguriro@example.com"
    )

    # 3. Gender - Click visible label
    gender = driver.find_element(
        By.CSS_SELECTOR, "label[for='gender-radio-1']"
    )
    driver.execute_script("arguments[0].click();", gender)

    # 4. Mobile Number (10 digits required)
    driver.find_element(By.ID, "userNumber").send_keys(
        "3493246744"
    )

    # 5. Date of Birth
    dob = driver.find_element(By.ID, "dateOfBirthInput")
    dob.send_keys(Keys.CONTROL + "a")
    dob.send_keys("30 Oct 2004")
    dob.send_keys(Keys.ENTER)

    # 6. Subjects
    subjects = driver.find_element(By.ID, "subjectsInput")

    subjects.send_keys("Maths")
    subjects.send_keys(Keys.ENTER)

    subjects.send_keys("Computer Science")
    subjects.send_keys(Keys.ENTER)

    # 7. Hobbies - Click visible labels
    sports = driver.find_element(
        By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']"
    )
    driver.execute_script("arguments[0].click();", sports)

    reading = driver.find_element(
        By.CSS_SELECTOR, "label[for='hobbies-checkbox-2']"
    )
    driver.execute_script("arguments[0].click();", reading)

    # 8. Picture Upload
    sample_img = os.path.abspath("test_pic.png")

    # Create a valid small PNG image
    import base64

    png_data = base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/"
        "bXcAAAAASUVORK5CYII="
    )

    with open(sample_img, "wb") as f:
        f.write(png_data)

    driver.find_element(
        By.ID, "uploadPicture"
    ).send_keys(sample_img)

    # 9. Current Address
    driver.find_element(By.ID, "currentAddress").send_keys(
        "223, Gulshan-e-Iqbal, Karachi"
    )

    # 10. State Dropdown
    state = driver.find_element(By.ID, "react-select-3-input")
    state.send_keys("NCR")
    state.send_keys(Keys.ENTER)

    # 11. City Dropdown
    city = driver.find_element(By.ID, "react-select-4-input")
    city.send_keys("Delhi")
    city.send_keys(Keys.ENTER)

    # 12. Submit Form
    submit_btn = driver.find_element(By.ID, "submit")

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn
    )

    wait.until(EC.element_to_be_clickable(
        (By.ID, "submit")
    ))

    driver.execute_script("arguments[0].click();", submit_btn)

    print("Form successfully filled and submitted!")

    # Verify submission
    wait.until(EC.visibility_of_element_located(
        (By.ID, "example-modal-sizes-title-lg")
    ))

    print("SUCCESS: Registration form submitted successfully!")

except Exception as e:
    print("Error:", e)

finally:
    print("Browser will remain open for 120 seconds.")
    time.sleep(120)
    driver.quit()
