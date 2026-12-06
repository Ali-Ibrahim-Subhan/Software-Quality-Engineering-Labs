# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

browser = webdriver.Chrome(options=options)

browser.maximize_window()
browser.get("https://www.google.com")
time.sleep(3)

old_title = browser.title
print("Website Title Before Refresh:", old_title)

browser.refresh()
time.sleep(3)

new_title = browser.title
print("Website Title After Refresh:", new_title)

if old_title == new_title:
    print("Refresh Successful! Website title is unchanged.")
else:
    print("Website title has changed after refresh.")

browser.quit()

print("Browser Closed Successfully!")

