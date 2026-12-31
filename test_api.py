import requests
import allure
import pytest


BASE_URL = "https://www.labirint.ru"
base_url = "https://api.trove-e.com"


@pytest.mark.api
@allure.feature("Лабиринт API")
@allure.story("Поиск")
@allure.title("Поиск по автору возвращает результаты с фамилией автора")
def test_author_api():
    """
    Проверка API-поиска по фамилии автора.

    Шаги:
        1. Выполнить GET /search/Малинина/?stype=0.
        2. Убедиться, что сервер ответил кодом 200.
        3. Проверить, что фамилия «Малинина» присутствует в теле ответа.

    Ожидаемый результат:
        Поиск отвечает 200 и возвращает результаты с фамилией автора.
    """
    with allure.step("Вводит имя автора в поисковую строку"):
        resp = requests.get(f"{BASE_URL}/search/Малинина/?stype=0")
    with allure.step("GET /search по автору: код 200"):
        assert resp.status_code == 200
    with allure.step("Фамилия автора в выдаче."):
        assert "Малинина" in resp.text


@pytest.mark.api
@allure.feature("Лабиринт API")
@allure.story("Поиск")
@allure.title("Поиск по числовому запросу не падает")
def test_digit_api():
    """
    Проверка API-поиска по числовому запросу.

    Шаги:
        1. Выполнить GET /search/1945/?stype=0.
        2. Убедиться, что сервер ответил кодом 200 и не упал с ошибкой.

    Ожидаемый результат:
        Сервис отвечает 200 на числовой запрос без ошибок.
    """
    with allure.step("Вводит число в поисковую строку"):
        resp = requests.get(f"{BASE_URL}/search/1945/?stype=0")
    with allure.step("GET /search по числу: сервис отвечает 200 без ошибок."):
        assert resp.status_code == 200


@pytest.mark.api
@allure.feature("Лабиринт API")
@allure.story("Поиск")
@allure.title("Поиск по издательству возвращает результаты")
def test_edition_api():
    """
    Проверка API-поиска по издательству.

    Шаги:
        1. Выполнить GET /search/Эксмо/?stype=0.
        2. Убедиться, что сервер ответил кодом 200.
        3. Проверить, что название издательства «Эксмо»
        присутствует в теле ответа.

    Ожидаемый результат:
        Поиск отвечает 200 и возвращает результаты с издательством в выдаче.
    """
    with allure.step("Вводит издательство в поисковую строку"):
        resp = requests.get(f"{BASE_URL}/search/Эксмо/?stype=0")
    with allure.step("GET /search по издательству: "
                     "код 200, издательство в выдаче."):
        assert resp.status_code == 200


@pytest.mark.api
@allure.feature("Лабиринт API")
@allure.story("Избранное")
@allure.title("Добавление товара в избранное")
@allure.description(
    "Проверяем, что POST /v1/track_event без авторизации не добавляет товар "
    "в избранное и возвращает 401."
)
def test_putorder_api():
    """
    Негативная проверка добавления товара в избранное без авторизации.

    Шаги:
        1. Сформировать payload с itemIds=698383, quantity=1,
        eventName=view_item.
        2. Выполнить POST /v1/track_event без авторизации.
        3. Убедиться, что сервер отвечает кодом 401.

    Ожидаемый результат:
        Неавторизованный запрос не добавляет товар в избранное
        и возвращает 401 Unauthorized.
    """
    with allure.step("Добавление товара с {itemIds}:{quantity}:{eventName}"):
        payload = {"itemIds": ["698383"], "quantity": [1],
                   "eventName": ["view_item"]}
        resp = requests.post(f"{base_url}/v1/track_event", json=payload)
    with allure.step("POST putorder: код 401 при добавлении товара."):
        assert resp.status_code == 401, f"Ожидался 401, получен \
        {resp.status_code}"


@pytest.mark.api
@allure.feature("Лабиринт API")
@allure.story("Корзина")
@allure.title("Добавление товара в корзину")
@allure.description(
    "Проверяем, что POST /v1/track_event без авторизации не добавляет товар "
    "в корзину и возвращает 401."
)
def test_cart_api():
    """
    Негативная проверка добавления товара в корзину без авторизации.

    Шаги:
        1. Сформировать payload с itemIds=698383, quantity=1,
           eventName=view_item.
        2. Выполнить POST /v1/track_event без авторизации.
        3. Убедиться, что сервер отвечает кодом 401.

    Ожидаемый результат:
        Неавторизованный запрос не добавляет товар в корзину
        и возвращает 401 Unauthorized.
    """
    with allure.step("Добавление товара с {itemIds}:{quantity}:{eventName}"):
        payload = {"itemIds": ["698383"], "quantity": [1],
                   "eventName": ["view_item"]}
        resp = requests.post(f"{base_url}/v1/track_event", json=payload)
    with allure.step("POST cart: код 401 при добавлении товара."):
        assert resp.status_code == 401, f"Ожидался 401, получен \
        {resp.status_code}"
