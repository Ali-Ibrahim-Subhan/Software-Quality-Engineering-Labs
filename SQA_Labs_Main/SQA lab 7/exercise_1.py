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
    driver.execute_script("arguments[0].click();", submit_btn)
    print("Submit Button Clicked Successfully!")

    first_name = wait.until(
        EC.visibility_of_element_located((By.ID, "firstName"))
    )
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        first_name,
    )

    current_value = first_name.get_attribute("value") or ""
    border_color = first_name.value_of_css_property("border-color")
    border_style = first_name.value_of_css_property("border-style")
    border_width = first_name.value_of_css_property("border-width")
    css_class = first_name.get_attribute("class") or ""

    print("\n----- First Name Validation -----")
    print("First Name Value:", repr(current_value))
    print("First Name Class:", css_class)
    print("First Name Border Color:", border_color)
    print("First Name Border Style:", border_style)
    print("First Name Border Width:", border_width)

    assert current_value == "", "Expected First Name field to be empty."
    print("\nTEST PASSED: First Name is empty.")

except Exception as e:
    error_path = os.path.join(BASE_DIR, "border_color_error.png")
    print("Error:", e)
    driver.save_screenshot(error_path)
    print("Screenshot saved successfully:", error_path)
    raise

finally:
    driver.quit()
    print("\nBrowser Closed Successfully!")