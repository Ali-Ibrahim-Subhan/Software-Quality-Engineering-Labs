# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Email        : alibrahimsubhan2@gmail.com
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    mobile_field = wait.until(
        EC.visibility_of_element_located((By.ID, "userNumber"))
    )
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        mobile_field,
    )

    # Enter alphabetical characters
    mobile_field.send_keys("ABCDEF")

    entered_value = mobile_field.get_attribute("value") or ""

    print("Entered Alphabetical Characters: ABCDEF")
    print("Actual Mobile Field Value:", repr(entered_value))

    if entered_value == "":
        print("Test Passed: Alphabetical characters were not accepted.")
    else:
        print("Test Result: Field contains:", repr(entered_value))

except Exception as e:
    error_path = os.path.join(BASE_DIR, "mobile_alpha_error.png")
    print("Error:", e)
    driver.save_screenshot(error_path)
    print("Error screenshot saved to:", error_path)
    raise

finally:
    driver.quit()