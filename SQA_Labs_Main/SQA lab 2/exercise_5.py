from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

options = Options()
options.add_argument("--headless=new")

driver = webdriver.Chrome(options=options)
try:
  driver.get("https://www.w3schools.com/html/html_tables.asp")
  wait = WebDriverWait(driver, 2)

  cell = wait.until(
      EC.visibility_of_element_located(
          (By.XPATH, "//table[@id='customers']//tr[2]/td[2]")
      )
  )
  print("Success! Cell Text:", cell.text)
finally:
  driver.quit()