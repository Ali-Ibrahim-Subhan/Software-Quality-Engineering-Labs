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

driver = webdriver.Chrome(options=options)
try:
  driver.get("https://www.w3schools.com/html/html_forms.asp")
  wait = WebDriverWait(driver, 2)

  wait.until(
      EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
  )
  inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

  print("Success! Total text input fields:", len(inputs))
  for idx, field in enumerate(inputs, start=1):
    print(
        f"Input {idx} -> ID: {field.get_attribute('id') or 'None'} | Name:"
        f" {field.get_attribute('name') or 'None'}"
    )
finally:
  driver.quit()