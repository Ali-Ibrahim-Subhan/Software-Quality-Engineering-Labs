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

  # --------------------------------
  # 1. ENABLE AFTER BUTTON
  # --------------------------------
  enable_btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
  driver.execute_script("arguments[0].scrollIntoView(true);", enable_btn)
  enable_btn.click()
  assert enable_btn.is_enabled() is True
  print("1. Enable After button clicked successfully!")

  # --------------------------------
  # 2. COLOR CHANGE BUTTON
  # --------------------------------
  color_btn = driver.find_element(By.ID, "colorChange")
  driver.execute_script("arguments[0].scrollIntoView(true);", color_btn)
  wait.until(lambda d: "text-danger" in color_btn.get_attribute("class"))
  assert "text-danger" in color_btn.get_attribute("class")
  print("2. Color Change button text:", color_btn.text)
  print("Color changed successfully!")

  # --------------------------------
  # 3. VISIBLE AFTER BUTTON
  # --------------------------------
  visible_btn = wait.until(EC.element_to_be_clickable((By.ID, "visibleAfter")))
  driver.execute_script("arguments[0].scrollIntoView(true);", visible_btn)
  visible_btn.click()
  assert visible_btn.is_displayed() is True
  print("3. Visible After button clicked successfully!")

  print("\nAll dynamic elements handled successfully!")

finally:
  driver.quit()