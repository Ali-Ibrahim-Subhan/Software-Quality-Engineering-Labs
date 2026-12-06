# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
  driver.get("https://demoqa.com/dynamic-properties")
  wait = WebDriverWait(driver, 5)

  # Wait until the button is enabled (not just present in the DOM)
  btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
  driver.execute_script("arguments[0].scrollIntoView(true);", btn)

  print("Button text:", btn.text)
  print("Button enabled:", btn.is_enabled())
  assert btn.is_enabled() is True

  btn.click()
  print("Button located and clicked successfully!")

finally:
  driver.quit()