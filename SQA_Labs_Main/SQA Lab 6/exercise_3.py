# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================


import os
import unittest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 15)

    def test_page_title(self):
        self.driver.get("https://www.google.com")
        try:
            self.wait.until(EC.title_contains("Google"))
            self.assertIn("Google", self.driver.title)
            print("Test Passed: Google title found!")
        except AssertionError:
            screenshot_path = os.path.join(BASE_DIR, "failure_screenshot.png")
            self.driver.save_screenshot(screenshot_path)
            print("Test Failed: Screenshot saved to:", screenshot_path)
            raise

    def tearDown(self):
        if hasattr(self, "driver") and self.driver:
            self.driver.quit()


if __name__ == "__main__":
    unittest.main()