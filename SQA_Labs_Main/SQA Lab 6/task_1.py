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

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def capture_site_screenshot(
    driver, wait, url: str, filename: str, ready_locator=None
) -> str:
  driver.get(url)
  wait.until(
      lambda d: d.execute_script("return document.readyState") == "complete"
  )
  if ready_locator is not None:
    wait.until(EC.presence_of_element_located(ready_locator))

  output_path = os.path.join(BASE_DIR, filename)
  saved = driver.save_screenshot(output_path)
  assert saved is True
  assert os.path.exists(output_path) and os.path.getsize(output_path) > 0
  return output_path


driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
  google_path = capture_site_screenshot(
      driver, wait, "https://www.google.com", "google.png"
  )
  print("Google screenshot saved:", google_path)

  wiki_path = capture_site_screenshot(
      driver,
      wait,
      "https://www.wikipedia.org",
      "wikipedia.png",
      ready_locator=(By.ID, "searchInput"),
  )
  print("Wikipedia screenshot saved:", wiki_path)

  yt_path = capture_site_screenshot(
      driver,
      wait,
      "https://www.youtube.com",
      "youtube.png",
      ready_locator=(By.TAG_NAME, "body"),
  )
  print("YouTube screenshot saved:", yt_path)

finally:
  driver.quit()