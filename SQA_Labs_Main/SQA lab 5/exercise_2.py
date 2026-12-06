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
  wait = WebDriverWait(driver, 15)

  # Wait until button becomes visible and enabled
  btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
  driver.execute_script("arguments[0].scrollIntoView(true);", btn)
  btn.click()
  print("Button clicked after it became clickable.")

  # Wait until color-change element is visible
  elem = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
  driver.execute_script("arguments[0].scrollIntoView(true);", elem)
  assert elem.is_displayed() is True
  print("Color change element visible:", elem.text)

finally:
  driver.quit()