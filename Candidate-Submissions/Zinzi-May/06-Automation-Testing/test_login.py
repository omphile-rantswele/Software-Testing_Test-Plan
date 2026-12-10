from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_login_rejects_invalid_credentials(driver, base_url):
    driver.get(f"{base_url}/login")
    wait = WebDriverWait(driver, 15)

    email = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-qa='login-email']")))
    password = driver.find_element(By.CSS_SELECTOR, "[data-qa='login-password']")
    email.send_keys("qa.invalid.user@example.com")
    password.send_keys("not-a-real-password")
    driver.find_element(By.CSS_SELECTOR, "[data-qa='login-button']").click()

    error = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(normalize-space(), 'Your email or password is incorrect!')]"))
    )
    assert "incorrect" in error.text.lower()
