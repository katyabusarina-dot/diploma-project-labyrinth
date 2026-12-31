from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from selenium.webdriver.common.keys import Keys
import pytest

SEARCH_FIELD = (By.ID, "search-field")
SEARCH_RESULTS = (By.CLASS_NAME, "search-results")
BOOK_NAME = (By.CLASS_NAME, "product-card__name")
AUTHOR = (By.CLASS_NAME, "product-card__author")
SERIES = (By.CLASS_NAME, "product-card__info")


@pytest.mark.ui
@allure.feature("Лабиринт")
@allure.story("Поиск")
@allure.title("Заголовок главной страницы содержит слово 'Лабиринт'")
def test_check_title(browser):
    """
    Проверка заголовка (title) главной страницы Лабиринта.

    Шаги:
        1. Открыть главную страницу.
        2. Убедиться, что в заголовке окна браузера есть слово «Лабиринт».

    Ожидаемый результат:
        Заголовок страницы содержит слово «Лабиринт».
    """
    with allure.step("В заголовке главной страницы есть слово «Лабиринт»."):
        assert "Лабиринт" in browser.title


@pytest.mark.ui
@allure.feature("Лабиринт")
@allure.story("Поиск")
@allure.title("Поисковая строка отображается с корректным placeholder")
def test_search_field(browser):
    """
    Проверка поисковой строки на главной странице Лабиринта.

    Шаги:
        1. Дождаться, когда поисковая строка станет кликабельной
        (до 15 секунд).
        2. Убедиться, что она отображается на странице.
        3. Сверить placeholder со значением «Поиск по Лабиринту».

    Ожидаемый результат:
        Поисковая строка видна, её placeholder — «Поиск по Лабиринту».
    """
    with allure.step("Проверяет видимость поисковой строки."):
        search_field = WebDriverWait(browser, 15).until(
             EC.element_to_be_clickable(SEARCH_FIELD)
             )
    with allure.step("Поисковая строка отобразается"):
        assert search_field.is_displayed()
    with allure.step("В поисковой строке отображается 'Поиск по Лабиринту'"):
        assert search_field.get_attribute(
            "placeholder") == "Поиск по Лабиринту"


@pytest.mark.ui
@allure.feature("Лабиринт")
@allure.story("Поиск")
@allure.title("Поиск по названию книги")
def test_book_title(browser):
    """
    Проверка поиска книги по названию.

    Шаги:
        1. Дождаться, когда поисковая строка станет кликабельной
        (до 15 секунд).
        2. Ввести в неё название «Книга сказок».
        3. Убедиться, что в поле отобразилось введённое значение.
        4. Нажать Enter для запуска поиска.
        5. Дождаться загрузки результатов (до 25 секунд).
        6. Убедиться, что выдача не пустая.
        7. Проверить первые две карточки: в названиях встречаются слова
           «книга» или «сказ» (без учёта регистра).
    Ожидаемый результат:
        Поиск возвращает релевантные результаты — карточки книг
        с «Книга сказок» в названии.
    """
    with allure.step("Проверяет видимость поисковой строки."):
        book_title = WebDriverWait(browser, 15).until(
            EC.element_to_be_clickable(SEARCH_FIELD)
        )
    with allure.step("Вводит название книги в поисковую строку."):
        book_title.send_keys("Книга сказок")
    with allure.step("В поисковой строке отображается 'Книга сказок'"):
        assert book_title.get_attribute("value") == "Книга сказок"
    with allure.step("Нажимает кнопку поиска (Enter)."):
        book_title.send_keys(Keys.ENTER)
    with allure.step("Дожидается загрузки результатов поиска."):
        WebDriverWait(browser, 25).until(
            EC.presence_of_all_elements_located(BOOK_NAME)
        )
    with allure.step("Проверяет, что книга отображается."):
        results = browser.find_elements(*BOOK_NAME)
        assert len(results) > 0, "Выдает список книг"
    with allure.step("Проверяет, что в названиях карточек "
                     "есть 'Книга сказок'."):
        for card in results[:2]:  # первые 2 карточек
            title_text = card.get_attribute("title").strip().lower()
            assert "книга" in title_text or "сказ" in title_text, (
                f"В выдаче нерелевантный результат: {title_text}"
            )


@pytest.mark.ui
@allure.feature("Лабиринт")
@allure.story("Поиск")
@allure.title("Поиск по автору")
def test_author(browser):
    """
    Проверка поиска по фамилии автора.

    Шаги:
        1. Дождаться, когда поисковая строка станет кликабельной
        (до 15 секунд).
        2. Ввести в неё фамилию автора «Малинина».
        3. Убедиться, что в поле отобразилось введённое значение.
        4. Нажать Enter для запуска поиска.
        5. Дождаться загрузки результатов (до 15 секунд).
        6. Убедиться, что выдача не пустая.
        7. Проверить, что фамилия «Малинина» встречается
        хотя бы в одной карточке.

    Ожидаемый результат:
        Поиск возвращает результаты, и фамилия автора присутствует
        в карточках выдачи.
    """

    with allure.step("Проверяет видимость поисковой строки."):
        author = WebDriverWait(browser, 15).until(
                EC.element_to_be_clickable(SEARCH_FIELD)
            )
    with allure.step("Вводит название книги в поисковую строку."):
        author.send_keys("Малинина")
    with allure.step("В поисковой строке отображается 'Малинина'"):
        assert author.get_attribute("value") == "Малинина"
    with allure.step("Нажимает кнопку поиска (Enter)."):
        author.send_keys(Keys.ENTER)
    with allure.step("Дожидается загрузки результатов поиска."):
        WebDriverWait(browser, 15).until(
            EC.presence_of_all_elements_located(AUTHOR)
            )
    with allure.step("Проверяет, что книга отображается."):
        results = browser.find_elements(*AUTHOR)
        assert len(results) > 0, "Выдает список книг"
    with allure.step("Проверяет, что автор найден в карточках."):
        author_elements = browser.find_elements(*AUTHOR)
        authors_text = [a.text.strip() for a in author_elements]
        assert any("Малинина" in a for a in authors_text)


@pytest.mark.ui
@allure.feature("Лабиринт")
@allure.story("Поиск")
@allure.title("Поиск по серии")
def test_series(browser):
    """
    Проверка поиска по названию серии книг.

    Шаги:
        1. Дождаться, когда поисковая строка станет кликабельной
        (до 15 секунд).
        2. Ввести в неё название серии «Сам себе психолог».
        3. Убедиться, что в поле отобразилось введённое значение.
        4. Нажать Enter для запуска поиска.
        5. Дождаться загрузки результатов (до 20 секунд).
        6. Убедиться, что выдача не пустая.
        7. Проверить, что название серии встречается хотя бы в одной карточке.

    Ожидаемый результат:
        Поиск возвращает книги серии «Сам себе психолог»,
        и название серии присутствует в карточках выдачи.
    """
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
    with allure.step("Нажимает кнопку поиска (Enter)."):
        series.send_keys(Keys.ENTER)
    with allure.step("Дожидается загрузки результатов поиска."):
        WebDriverWait(browser, 20).until(
            EC.presence_of_all_elements_located(SERIES)
                )
    with allure.step("Проверяет, что книга отображается."):
        results = browser.find_elements(*SERIES)
        assert len(results) > 0, "Выдает список книг"
    with allure.step("Проверяет, что автор найден в карточках."):
        series_elements = browser.find_elements(*SERIES)
        series_text = [a.text.strip() for a in series_elements]
        assert any("Сам себе психолог" in a for a in series_text)
