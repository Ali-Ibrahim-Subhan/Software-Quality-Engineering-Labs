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

  confirm_button = wait.until(
      EC.element_to_be_clickable((By.ID, "confirmButton"))
  )
  driver.execute_script("arguments[0].scrollIntoView(true);", confirm_button)
  confirm_button.click()

  confirm = wait.until(EC.alert_is_present())
  confirm_text = confirm.text
  print("Confirm text:", confirm_text)
  assert "Do you confirm action?" in confirm_text

  # Click Cancel (Dismiss)
  confirm.dismiss()

  result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
  print("Page result:", result.text)
  assert "You selected Cancel" in result.text

  print("Success! Confirm dialog dismissed and verified.")

finally:
  driver.quit()