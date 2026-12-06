# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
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
    print("Website Opened Successfully!")

    invalid_emails = [
        "notanemail",
        "missing@",
        "@nodomain.com",
        "user@.com",
    ]
    valid_email = "test@example.com"

    email_field = wait.until(
        EC.visibility_of_element_located((By.ID, "userEmail"))
    )
    submit_btn = wait.until(
        EC.presence_of_element_located((By.ID, "submit"))
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn,
    )

    print("\n========== INVALID EMAIL TESTING ==========")
    for email in invalid_emails:
        email_field.clear()
        email_field.send_keys(email)

        driver.execute_script(
            "arguments[0].click();",
            submit_btn,
        )

        is_valid = driver.execute_script(
            "return arguments[0].checkValidity();",
            email_field,
        )
        validation_message = driver.execute_script(
            "return arguments[0].validationMessage;",
            email_field,
        )
        border_color = email_field.value_of_css_property("border-color")

        print("\nEmail:", repr(email))
        print("Is Valid:", is_valid)
        print("Validation Message:", validation_message)
        print("Border Color:", border_color)
        assert is_valid is False, f"Expected invalid email '{email}' to fail validation."
        print("--------------------------")

    print("\n========== VALID EMAIL TESTING ==========")
    email_field.clear()
    email_field.send_keys(valid_email)

    driver.execute_script(
        "arguments[0].click();",
        submit_btn,
    )

    valid_status = driver.execute_script(
        "return arguments[0].checkValidity();",
        email_field,
    )
    valid_message = driver.execute_script(
        "return arguments[0].validationMessage;",
        email_field,
    )
    valid_border_color = email_field.value_of_css_property("border-color")

    print("Valid Email Entered:", email_field.get_attribute("value"))
    print("Is Valid:", valid_status)
    print("Validation Message:", valid_message)
    print("Border Color:", valid_border_color)

    assert valid_status is True, f"Expected valid email '{valid_email}' to pass validation."
    print("\nTEST PASSED: Valid email format accepted!")
    print("\nEmail Validation Testing Completed!")

except Exception as e:
    error_path = os.path.join(BASE_DIR, "email_validation_error.png")
    print("Error:", e)
    driver.save_screenshot(error_path)
    print("Error screenshot saved to:", error_path)
    raise

finally:
    driver.quit()
    print("Browser Closed Successfully!")