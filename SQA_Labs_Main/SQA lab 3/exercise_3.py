# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)

try:
    driver.get("https://demoqa.com/automation-practice-form")
    wait = WebDriverWait(driver, 10)

    first_name_val = "Ali Ibrahim"
    last_name_val = "Subhan"
    email_val = "alibrahimsubhan2@gmail.com"
    mobile_val = "3092448355"

    # Enter First Name
    first_name = wait.until(
        EC.visibility_of_element_located((By.ID, "firstName"))
    )
    first_name.send_keys(first_name_val)

    # Enter Last Name
    last_name = driver.find_element(By.ID, "lastName")
    last_name.send_keys(last_name_val)

    # Enter Email
    email = driver.find_element(By.ID, "userEmail")
    email.send_keys(email_val)

    # Select Gender
    gender_label = driver.find_element(
        By.XPATH, "//label[@for='gender-radio-1']"
    )

    driver.execute_script(
        "arguments[0].scrollIntoView(true);", gender_label
    )

    driver.execute_script(
        "arguments[0].click();", gender_label
    )

    gender_input = driver.find_element(By.ID, "gender-radio-1")

    # Enter Mobile Number
    mobile = driver.find_element(By.ID, "userNumber")
    mobile.send_keys(mobile_val)

    # Verify Form Details
    assert first_name.get_attribute("value") == first_name_val
    assert last_name.get_attribute("value") == last_name_val
    assert email.get_attribute("value") == email_val
    assert mobile.get_attribute("value") == mobile_val
    assert gender_input.is_selected()

    # Print Results
    print("Success! First Name:", first_name.get_attribute("value"))
    print("Success! Last Name:", last_name.get_attribute("value"))
    print("Success! Email:", email.get_attribute("value"))
    print("Success! Mobile:", mobile.get_attribute("value"))
    print("Success! Gender Selected:", gender_input.is_selected())

    print("All form values verified successfully!")

finally:
    driver.quit()
