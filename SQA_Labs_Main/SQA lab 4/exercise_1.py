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
  driver.get("https://demoqa.com/alerts")
  wait = WebDriverWait(driver, 10)

  alert_button = wait.until(EC.element_to_be_clickable((By.ID, "alertButton")))
  driver.execute_script("arguments[0].scrollIntoView(true);", alert_button)
  alert_button.click()

  alert = wait.until(EC.alert_is_present())
  alert_text = alert.text
  print("Alert text:", alert_text)
  assert "You clicked a button" in alert_text

  alert.accept()
  print("Success! Alert accepted.")

finally:
  driver.quit()