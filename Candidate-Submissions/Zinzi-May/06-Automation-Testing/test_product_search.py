from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_search_returns_matching_product(driver, base_url):
    driver.get(f"{base_url}/products")
    wait = WebDriverWait(driver, 15)

    search = wait.until(EC.visibility_of_element_located((By.ID, "search_product")))
    search.send_keys("Blue Top")
    driver.find_element(By.ID, "submit_search").click()

    results = wait.until(
        EC.visibility_of_all_elements_located((By.CSS_SELECTOR, ".productinfo p"))
    )
    product_names = [element.text.strip() for element in results]
    assert any("Blue Top" in name for name in product_names), (
        f"Expected Blue Top in search results, got: {product_names}"
    )
