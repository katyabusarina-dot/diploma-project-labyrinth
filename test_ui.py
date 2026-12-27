from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


SEARCH_FIELD = (By.ID, "search-field")


@allure.feature("Лабиринт")
@allure.title("Заголовок главной страницы содержит слово 'Лабиринт'")
def test_check_title(browser):
    with allure.step("В заголовке главной страницы есть слово «Лабиринт»."):
        assert "Лабиринт" in browser.title


@allure.feature("Лабиринт")
@allure.title("Поисковая строка отображается с корректным placeholder")
def test_search_field(browser):
    with allure.step("Проверяет видимость поисковой строки."):
        search_field = WebDriverWait(browser, 15).until(
             EC.element_to_be_clickable(SEARCH_FIELD)
             )
    with allure.step("Поисковая строка отобразается"):
        assert search_field.is_displayed()
    with allure.step("В поисковой строке отображается 'Поиск по Лабиринту'"):
        assert search_field.get_attribute(
            "placeholder") == "Поиск по Лабиринту"


@allure.feature("Лабиринт")
@allure.title("Поиск по названию книги")
def test_book_title(browser):
    with allure.step("Проверяет видимость поисковой строки."):
        book_title = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable(SEARCH_FIELD)
        )
    with allure.step("Вводит название книги в поисковую строку."):
        book_title.send_keys("Книга сказок")
    with allure.step("Поисковая строка отобразается"):
        assert book_title.is_displayed()
    with allure.step("В поисковой строке отображается 'Книга сказок'"):
        assert book_title.get_attribute("value") == "Книга сказок"


@allure.feature("Лабиринт")
@allure.title("Поиск по автору")
def test_author(browser):
    with allure.step("Проверяет видимость поисковой строки."):
        author = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable(SEARCH_FIELD)
        )
    with allure.step("Вводит имя автора в поисковую строку"):
        author.send_keys("Бронте Эмили")
    with allure.step("Поисковая строка отобразается"):
        assert author.is_displayed()
    with allure.step("В поисковой строке отображается 'Бронте Эмили'"):
        assert author.get_attribute("value") == "Бронте Эмили"


@allure.feature("Лабиринт")
@allure.title("Поиск по серии")
def test_series(browser):
    with allure.step("Проверяет видимость поисковой строки."):
        series = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable(SEARCH_FIELD)
        )
    with allure.step("Вводит серию в поисковую строку 'Сам себе психолог'"):
        series.send_keys("Сам себе психолог")
    with allure.step("Поисковая строка отобразается"):
        assert series.is_displayed()
    with allure.step("В поисковой строке отображается 'Сам себе психолог'"):
        assert series.get_attribute("value") == "Сам себе психолог"
