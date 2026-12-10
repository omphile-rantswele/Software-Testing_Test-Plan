from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_add_product_to_cart(driver, base_url):
    driver.get(f"{base_url}/products")
    wait = WebDriverWait(driver, 15)

    add_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.add-to-cart[data-product-id='1']"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_button)
    add_button.click()

    wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(normalize-space(), 'Added!')]")))
    driver.get(f"{base_url}/view_cart")
    product_row = wait.until(EC.visibility_of_element_located((By.ID, "product-1")))
    assert product_row.is_displayed()
    assert product_row.find_element(By.CSS_SELECTOR, ".cart_description").text.strip()
