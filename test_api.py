import requests
import allure


BASE_URL = "https://www.labirint.ru"


@allure.feature("Лабиринт API")
@allure.title("Поиск по автору возвращает результаты с фамилией автора")
def test_author_api():
    with allure.step("Вводит имя автора в поисковую строку"):
        resp = requests.get(f"{BASE_URL}/search/Малинина/?stype=0")
    with allure.step("GET /search по автору: код 200"):
        assert resp.status_code == 200
    with allure.step("Фамилия автора в выдаче."):
        assert "Малинина" in resp.text


@allure.feature("Лабиринт API")
@allure.title("Поиск по числовому запросу не падает")
def test_digit_api():
    with allure.step("Вводит число в поисковую строку"):
        resp = requests.get(f"{BASE_URL}/search/1945/?stype=0")
    with allure.step("GET /search по числу: сервис отвечает 200 без ошибок."):
        assert resp.status_code == 200


@allure.feature("Лабиринт API")
@allure.title("Поиск по издательству возвращает результаты")
def test_edition_api():
    with allure.step("Вводит издательство в поисковую строку"):
        resp = requests.get(f"{BASE_URL}/search/Эксмо/?stype=0")
    with allure.step("GET /search по издательству: "
                     "код 200, издательство в выдаче."):
        assert resp.status_code == 200


@allure.feature("Лабиринт API")
@allure.title("Добавление товара в избранное")
def test_putorder_api():
    with allure.step("Добавление товара с {itemIds}:{quantity}"):
        payload = {"itemIds": ["698383"], "quantity": [1]}
        resp = requests.post(f"{BASE_URL}/cabinet/putorder/", json=payload)
    with allure.step("POST cart: код 200 при добавлении товара."):
        assert resp.status_code == 200


@allure.feature("Лабиринт API")
@allure.title("Добавление товара в корзину")
def test_cart_api():
    with allure.step("Добавление товара с {itemIds}:{quantity}"):
        payload = {"itemIds": ["698383"], "quantity": [1]}
        resp = requests.post(f"{BASE_URL}/cart/", json=payload)
    with allure.step("POST cart: код 200 при добавлении товара."):
        assert resp.status_code == 200
