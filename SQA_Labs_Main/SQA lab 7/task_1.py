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
wait = WebDriverWait(driver, 20)

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    print("Website Opened Successfully!")

    submit_btn = wait.until(
        EC.presence_of_element_located((By.ID, "submit"))
    )
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn,
    )
    driver.execute_script(
        "arguments[0].click();",
        submit_btn,
    )
    print("Submit Button Clicked Successfully!")

    wait.until(
        lambda d: (
            "field-error" in (d.find_element(By.ID, "firstName").get_attribute("class") or "")
            or "is-invalid" in (d.find_element(By.ID, "firstName").get_attribute("class") or "")
            or len(d.find_elements(By.CSS_SELECTOR, "input:invalid")) > 0
        )
    )

    first_name = driver.find_element(By.ID, "firstName")
    last_name = driver.find_element(By.ID, "lastName")
    mobile = driver.find_element(By.ID, "userNumber")

    print("\n========== REQUIRED FIELDS ==========")
    print("First Name Required:", first_name.get_attribute("required"))
    print("Last Name Required:", last_name.get_attribute("required"))
    print("Mobile Required:", mobile.get_attribute("required"))

    print("\n========== FIELD VALUES ==========")
    print("First Name Value:", repr(first_name.get_attribute("value") or ""))
    print("Last Name Value:", repr(last_name.get_attribute("value") or ""))
    print("Mobile Value:", repr(mobile.get_attribute("value") or ""))

    print("\n========== VALIDATION CHECK ==========")
    invalid_fields = driver.find_elements(By.CSS_SELECTOR, "input:invalid")

    if invalid_fields:
        for field in invalid_fields:
            field_id = field.get_attribute("id") or field.get_attribute("name") or "<unnamed>"
            print(f"{field_id} is INVALID (Required)")
        print("\nTEST PASSED: Empty form validation working!")
    else:
        print("No HTML invalid fields detected.")
        print("Check the form validation manually.")

except Exception as e:
    error_path = os.path.join(BASE_DIR, "error_screenshot.png")
    print("\nTEST FAILED!")
    print("Error:", e)
    driver.save_screenshot(error_path)
    print("Screenshot saved:", error_path)
    raise

finally:
    driver.quit()
    print("\nBrowser Closed Successfully!")