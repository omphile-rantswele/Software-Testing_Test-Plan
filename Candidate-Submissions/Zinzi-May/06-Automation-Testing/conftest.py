import os

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    browser = os.getenv("BROWSER", "chrome").strip().lower()
    headless = os.getenv("HEADLESS", "true").strip().lower() not in {"0", "false", "no"}

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        instance = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        instance = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Unsupported BROWSER={browser!r}; use chrome or firefox")

    instance.implicitly_wait(0)
    yield instance
    instance.quit()


@pytest.fixture
def base_url():
    return os.getenv("BASE_URL", "https://automationexercise.com").rstrip("/")
