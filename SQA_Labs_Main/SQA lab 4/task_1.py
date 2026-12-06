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

wait = WebDriverWait(driver, 10)

try:
  driver.get("https://demoqa.com/alerts")

  # --------------------------------
  # 1. SIMPLE ALERT
  # --------------------------------
  alert_btn = wait.until(EC.element_to_be_clickable((By.ID, "alertButton")))
  driver.execute_script("arguments[0].scrollIntoView(true);", alert_btn)
  alert_btn.click()

  simple_alert = wait.until(EC.alert_is_present())
  print("Simple Alert:", simple_alert.text)
  assert "You clicked a button" in simple_alert.text
  simple_alert.accept()
  print("Simple Alert: Accepted")

  # --------------------------------
  # 2. CONFIRMATION ALERT
  # --------------------------------
  confirm_btn = wait.until(
      EC.element_to_be_clickable((By.ID, "confirmButton"))
  )
  driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
  confirm_btn.click()

  confirm_alert = wait.until(EC.alert_is_present())
  print("Confirm Alert:", confirm_alert.text)
  assert "Do you confirm action?" in confirm_alert.text
  confirm_alert.dismiss()

  confirm_result = wait.until(
      EC.visibility_of_element_located((By.ID, "confirmResult"))
  )
  print("Confirm Result:", confirm_result.text)
  assert "You selected Cancel" in confirm_result.text

  # --------------------------------
  # 3. PROMPT ALERT
  # --------------------------------
  prompt_btn = wait.until(EC.element_to_be_clickable((By.ID, "promtButton")))
  driver.execute_script("arguments[0].scrollIntoView(true);", prompt_btn)
  prompt_btn.click()

  prompt_alert = wait.until(EC.alert_is_present())
  print("Prompt Alert:", prompt_alert.text)
  assert "Please enter your name" in prompt_alert.text

  prompt_name = "ALI IBRAHIM SUBHAN"
  prompt_alert.send_keys(prompt_name)
  prompt_alert.accept()

  prompt_result = wait.until(
      EC.visibility_of_element_located((By.ID, "promptResult"))
  )
  print("Prompt Result:", prompt_result.text)
  assert f"You entered {prompt_name}" in prompt_result.text

  print("\nAll Three Alerts Handled Successfully!")

finally:
  driver.quit()
  