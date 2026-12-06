# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

chrome_options = Options()
chrome_options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

browser = webdriver.Chrome(options=chrome_options)

browser.get("https://www.google.com")

browser.maximize_window()

print("Browser Name: Google Chrome")
print("Website Title:", browser.title)
print("Website URL:", browser.current_url)

search_box = browser.find_element(By.NAME, "q")
search_box.send_keys("Python Selenium")
search_box.submit()

print("Search Results Page:", browser.title)

browser.quit()
