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


def save_verified_screenshot(element, filename: str) -> str:
  driver.execute_script(
      "arguments[0].scrollIntoView({block: 'center'});", element
  )
  assert element.is_displayed() is True

  output_path = os.path.join(BASE_DIR, filename)
  saved = element.screenshot(output_path)
  assert saved is True
  assert os.path.exists(output_path) and os.path.getsize(output_path) > 0
  return output_path


driver = webdriver.Chrome()
driver.maximize_window()

try:
  driver.get("https://www.google.com")
  wait = WebDriverWait(driver, 15)

  print("Current URL:", driver.current_url)
  print("Page Title:", driver.title)

  logo_selector = "img[alt='Google'], svg[aria-label='Google']"

  try:
    target = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, logo_selector))
    )
    print("Matched logo tag:", target.tag_name.lower())
    final_path = save_verified_screenshot(target, "google_logo.png")
  except TimeoutException:
    debug_path = os.path.join(BASE_DIR, "debug_google_page.png")
    driver.save_screenshot(debug_path)
    print("Logo timed out; saved debug screenshot:", debug_path)

    # Fallback: capture the search input element so the lab still produces an element screenshot
    search_selector = "textarea[name='q'], input[name='q']"
    target = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, search_selector))
    )
    print("Matched fallback search tag:", target.tag_name.lower())
    final_path = save_verified_screenshot(target, "google_search_box.png")

  print("Element screenshot saved successfully:", final_path)

finally:
  driver.quit()