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
time.sleep(2)

print("First Website Information:")
print("Website Name:", browser.title)
print("Website Address:", browser.current_url)

browser.get("https://www.wikipedia.org")
time.sleep(2)

print("\nSecond Website Information:")
print("Website Name:", browser.title)
print("Website Address:", browser.current_url)

browser.back()
time.sleep(2)

print("\nBack Navigation:")
print("Current Website:", browser.title)

browser.forward()
time.sleep(2)

print("\nForward Navigation:")
print("Current Website:", browser.title)

browser.refresh()
time.sleep(2)

print("\nPage Refresh:")
print("Updated Website:", browser.title)

browser.quit()



