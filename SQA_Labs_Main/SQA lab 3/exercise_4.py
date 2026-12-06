# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
  driver.get("https://demoqa.com/automation-practice-form")

  wait = WebDriverWait(driver, 15)

  first_name_val = "Ali Ibrahim"
  last_name_val = "Subhan"
  email_val = "alibrahimsubhan2@gmail.com"
  mobile_val = "3092448355"

  # First Name
  first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
  first_name.send_keys(first_name_val)

  # Last Name
  last_name = driver.find_element(By.ID, "lastName")
  last_name.send_keys(last_name_val)

  # Email
  email = driver.find_element(By.ID, "userEmail")
  email.send_keys(email_val)

  # Select Male Gender
  male_label = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
  driver.execute_script("arguments[0].scrollIntoView(true);", male_label)
  male_label.click()

  # Get actual radio input
  male_radio = driver.find_element(By.ID, "gender-radio-1")

  # Mobile Number
  mobile = driver.find_element(By.ID, "userNumber")
  mobile.send_keys(mobile_val)

  # Verify values
  print("First Name:", first_name.get_attribute("value"))
  print("Last Name:", last_name.get_attribute("value"))
  print("Email:", email.get_attribute("value"))
  print("Mobile:", mobile.get_attribute("value"))
  print("Male Selected:", male_radio.is_selected())

  # Assertions
  assert first_name.get_attribute("value") == first_name_val
  assert last_name.get_attribute("value") == last_name_val
  assert email.get_attribute("value") == email_val
  assert mobile.get_attribute("value") == mobile_val
  assert male_radio.is_selected()

  print("All form values verified successfully!")

  time.sleep(3)

finally:
  driver.quit()