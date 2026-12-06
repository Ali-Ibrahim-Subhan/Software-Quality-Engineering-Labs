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
  driver.get("https://demoqa.com/automation-practice-form")
  wait = WebDriverWait(driver, 15)

  # Wait for radio inputs and labels to load
  male = wait.until(EC.presence_of_element_located((By.ID, "gender-radio-1")))
  female = driver.find_element(By.ID, "gender-radio-2")
  other = driver.find_element(By.ID, "gender-radio-3")

  male_label = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
  female_label = driver.find_element(By.XPATH, "//label[@for='gender-radio-2']")

  print("Available Gender Options: Male, Female, Other")

  # Select Male
  driver.execute_script("arguments[0].scrollIntoView(true);", male_label)
  wait.until(EC.element_to_be_clickable(male_label)).click()

  print("Male Selected:", male.is_selected())
  assert male.is_selected() is True

  # Select Female
  driver.execute_script("arguments[0].scrollIntoView(true);", female_label)
  wait.until(EC.element_to_be_clickable(female_label)).click()

  print("After Selecting Female:")
  print("Male Selected:", male.is_selected())
  print("Female Selected:", female.is_selected())
  print("Other Selected:", other.is_selected())

  # Verify only Female is selected
  assert female.is_selected() is True
  assert male.is_selected() is False
  assert other.is_selected() is False

  print("Success: Only one gender option is selected!")

finally:
  driver.quit()