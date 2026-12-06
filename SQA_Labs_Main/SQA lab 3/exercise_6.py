# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()

try:
  driver.get("https://demoqa.com/select-menu")
  wait = WebDriverWait(driver, 15)

  dropdown_element = wait.until(
      EC.presence_of_element_located((By.ID, "oldSelectMenu"))
  )
  driver.execute_script("arguments[0].scrollIntoView(true);", dropdown_element)

  dropdown = Select(dropdown_element)

  # Select option by visible text
  dropdown.select_by_visible_text("Yellow")
  selected = dropdown.first_selected_option
  print("Selected by Visible Text:", selected.text)
  assert selected.text == "Yellow"

  # Select option by index
  dropdown.select_by_index(2)
  selected = dropdown.first_selected_option
  print("Selected by Index:", selected.text)
  assert selected.text == "Green"

  # Select option by value
  dropdown.select_by_value("4")
  selected = dropdown.first_selected_option
  print("Selected by Value:", selected.text)
  assert selected.text == "Purple"

  print("All dropdown selections verified successfully!")

finally:
  driver.quit()