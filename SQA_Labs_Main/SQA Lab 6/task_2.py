# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

import os
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

driver = webdriver.Chrome()
driver.maximize_window()

try:
  driver.get("https://www.wikipedia.org")
  wait = WebDriverWait(driver, 15)

  # Target the central title/header block; fall back to #www-wikipedia-org if layout differs
  header_selector = ".central-textlogo, #www-wikipedia-org"
  header = wait.until(
      EC.visibility_of_element_located((By.CSS_SELECTOR, header_selector))
  )

  driver.execute_script(
      "arguments[0].scrollIntoView({block: 'center'});", header
  )
  assert header.is_displayed() is True

  output_path = os.path.join(BASE_DIR, "wikipedia_header.png")
  saved = header.screenshot(output_path)
  assert saved is True
  assert os.path.exists(output_path) and os.path.getsize(output_path) > 0

  print("Header screenshot saved successfully:", output_path)

except TimeoutException:
  print("Timed out waiting for the Wikipedia header element to become visible.")

finally:
  driver.quit()
  