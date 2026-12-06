# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_argument("--headless=new")

driver = webdriver.Chrome(options=options)
try:
  driver.get("https://www.wikipedia.org/")
  hrefs = [
      a.get_attribute("href")
      for a in driver.find_elements(By.TAG_NAME, "a")
      if a.get_attribute("href")
  ]
  print("Success! Links found:", len(hrefs))
finally:
  driver.quit()