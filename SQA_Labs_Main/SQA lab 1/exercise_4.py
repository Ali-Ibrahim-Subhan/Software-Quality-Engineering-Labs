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
print("First Website:", browser.title)

browser.get("https://www.wikipedia.org")
time.sleep(2)
print("Second Website:", browser.title)

browser.get("https://www.instagram.com/")
time.sleep(2)
print("Third Website:", browser.title)

browser.back()
time.sleep(2)

browser.back()
time.sleep(2)

print("\nAfter Back Navigation:")
print("Current Website:", browser.title)

browser.forward()
time.sleep(2)

print("\nAfter Forward Navigation:")
print("Current Website:", browser.title)

browser.quit()

print("\nBrowser Closed Successfully!")
