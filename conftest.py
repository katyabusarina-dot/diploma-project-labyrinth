import allure
import pytest
from selenium import webdriver


BASE_URL = "https://www.labirint.ru"


@pytest.fixture
def browser():
    with allure.step("Открыть и настроить браузер"):
        browser = webdriver.Chrome()
        browser.get(BASE_URL)
        yield browser
    with allure.step("Закрыть браузер"):
        browser.quit()
