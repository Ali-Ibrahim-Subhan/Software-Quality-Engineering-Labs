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
  driver.get("https://www.saucedemo.com/")
  wait = WebDriverWait(driver, 10)

  wait.until(EC.presence_of_element_located((By.ID, "user-name")))
  print("Success! Username field found using ID")

  wait.until(EC.presence_of_element_located((By.NAME, "user-name")))
  print("Success! Username field found using NAME")

  wait.until(
      EC.presence_of_element_located((By.XPATH, "//input[@id='user-name']"))
  )
  print("Success! Username field found using XPATH")
finally:
  driver.quit()