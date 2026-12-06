# ==============================================================================
# Student Name : Ali Ibrahim Subhan
# Student ID   : CSC-23F-131
# Email        : alibrahimsubhan2@gmail.com
# Course / Lab : Software Quality Assurance (SQA) - Selenium WebDriver Lab
# ==============================================================================

import os
from urllib.parse import quote
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.maximize_window()

    html = """
    <html>
    <head>
        <title>Password Validation Test</title>
        <script>
            function validatePassword() {
                let password = document.getElementById("password").value;
                let confirmPassword = document.getElementById("confirmPassword").value;
                let error = document.getElementById("passwordError");

                if (password !== confirmPassword) {
                    error.innerText = "Passwords do not match!";
                    return false;
                }

                error.innerText = "Passwords match!";
                return false;
            }
        </script>
    </head>
    <body>
        <h2>Registration Form</h2>

        <form onsubmit="return validatePassword()">
            <label>Password:</label>
            <input type="password" id="password"><br><br>

            <label>Confirm Password:</label>
            <input type="password" id="confirmPassword"><br><br>

            <button type="submit" id="submit">Register</button>
            <p id="passwordError"></p>
        </form>
    </body>
    </html>
    """

    driver.get("data:text/html;charset=utf-8," + quote(html))

    password = wait.until(
        EC.visibility_of_element_located((By.ID, "password"))
    )
    confirm_password = driver.find_element(
        By.ID, "confirmPassword"
    )

    password.send_keys("Password2002")
    confirm_password.send_keys("Password2020")

    submit_btn = driver.find_element(By.ID, "submit")
    submit_btn.click()

    error_message = wait.until(
        EC.visibility_of_element_located((By.ID, "passwordError"))
    )

    actual_error = error_message.text
    print("\n--- Password Validation Results ---")
    print("Password:", password.get_attribute("value"))
    print("Confirm Password:", confirm_password.get_attribute("value"))
    print("Error Message:", actual_error)

    assert actual_error == "Passwords do not match!", (
        f"Expected 'Passwords do not match!', got {actual_error!r}"
    )
    print("\nTEST PASSED: Password mismatch detected!")

except Exception as e:
    error_path = os.path.join(BASE_DIR, "password_error.png")
    print("Error:", e)
    driver.save_screenshot(error_path)
    print("Error screenshot saved to:", error_path)
    raise

finally:
    driver.quit()
    print("\nBrowser Closed Successfully!")