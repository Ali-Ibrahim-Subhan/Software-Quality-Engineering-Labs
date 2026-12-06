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
  driver.get("https://demoqa.com/dynamic-properties")

  # --------------------------------
  # 1. IMPLICIT WAIT (DOM Presence Only)
  # --------------------------------
  driver.implicitly_wait(10)

  start_time = time.time()
  btn1 = driver.find_element(By.ID, "enableAfter")
  end_time = time.time()

  implicit_time = end_time - start_time
  print("Implicit Wait:")
  print("Button Text:", btn1.text)
  print("Button Enabled Immediately:", btn1.is_enabled())
  print("Time Taken:", round(implicit_time, 2), "seconds")
  assert btn1.text == "Will enable 5 seconds"

  # --------------------------------
  # 2. EXPLICIT WAIT (Clickable / Enabled)
  # --------------------------------
  # Disable implicit wait so it doesn't stack with WebDriverWait
  driver.implicitly_wait(0)

  # Refresh page to reset dynamic behavior
  driver.refresh()

  wait = WebDriverWait(driver, 10)
  start_time = time.time()
  btn2 = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
  end_time = time.time()

  explicit_time = end_time - start_time
  driver.execute_script("arguments[0].scrollIntoView(true);", btn2)

  print("\nExplicit Wait:")
  print("Button Text:", btn2.text)
  print("Button Enabled After Wait:", btn2.is_enabled())
  print("Time Taken:", round(explicit_time, 2), "seconds")
  assert btn2.is_enabled() is True

  btn2.click()
  print("Button clicked after becoming enabled!")

finally:
  driver.quit()