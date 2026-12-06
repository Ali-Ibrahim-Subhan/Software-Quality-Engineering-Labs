# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

from datetime import datetime
import os
import unittest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 15)

    def _save_failure_screenshot(self, prefix: str = "failure") -> str:
        shots_dir = os.path.join(BASE_DIR, "screenshots")
        os.makedirs(shots_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filepath = os.path.join(shots_dir, f"{prefix}_{timestamp}.png")
        saved = self.driver.save_screenshot(filepath)
        if saved and os.path.exists(filepath):
            print("Screenshot saved:", filepath)
        return filepath

    def test_page_title(self):
        self.driver.get("https://www.google.com")
        try:
            self.wait.until(EC.title_contains("Google"))
            self.assertIn("Google", self.driver.title)
            print(f"Test Passed! Title: {self.driver.title!r}")
        except TimeoutException:
            self._save_failure_screenshot("timeout")
            self.fail(
                f"Timed out waiting for 'Google' in title. "
                f"Current URL: {self.driver.current_url}, Title: {self.driver.title!r}"
            )
        except AssertionError:
            self._save_failure_screenshot("assertion_fail")
            print("Test Failed!")
            raise

    def tearDown(self):
        if hasattr(self, "driver") and self.driver:
            self.driver.quit()


if __name__ == "__main__":
    unittest.main()
    