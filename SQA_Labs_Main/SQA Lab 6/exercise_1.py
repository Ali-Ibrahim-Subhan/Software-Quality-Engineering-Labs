# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
  driver.get("https://www.wikipedia.org")
  wait = WebDriverWait(driver, 15)

  # Wait until main page content/search box is visible
  search_input = wait.until(
      EC.visibility_of_element_located((By.ID, "searchInput"))
  )
  assert search_input.is_displayed() is True

  # Save screenshot to file
  screenshot_path = "wikipedia_screenshot.png"
  saved = driver.save_screenshot(screenshot_path)
  assert saved is True
  assert os.path.exists(screenshot_path) and os.path.getsize(screenshot_path) > 0
  print("Screenshot saved successfully:", os.path.abspath(screenshot_path))

  # Get screenshot in Base64 format
  screenshot_b64 = driver.get_screenshot_as_base64()
  assert isinstance(screenshot_b64, str) and len(screenshot_b64) > 0
  print("Base64 characters:", len(screenshot_b64))

  # Get screenshot as PNG bytes
  screenshot_bytes = driver.get_screenshot_as_png()
  assert isinstance(screenshot_bytes, bytes) and len(screenshot_bytes) > 0
  print("PNG bytes:", len(screenshot_bytes))

finally:
  driver.quit()