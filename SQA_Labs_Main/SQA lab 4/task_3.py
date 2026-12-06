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

  prompt_button = wait.until(
      EC.element_to_be_clickable((By.ID, "promtButton"))
  )
  driver.execute_script("arguments[0].scrollIntoView(true);", prompt_button)
  prompt_button.click()

  prompt = wait.until(EC.alert_is_present())
  print("Prompt Message:", prompt.text)
  assert "Please enter your name" in prompt.text

  name = "Ali Ibrahim Subhan"
  prompt.send_keys(name)
  prompt.accept()

  result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
  print("Response Text:", result.text)
  assert name in result.text

  print("Success: Name verified in response!")

finally:
  driver.quit()