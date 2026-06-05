import allure
import requests
from test_data import BASE_URL, ORDERS_ENDPOINT, ERROR_NO_INGREDIENTS, INVALID_INGREDIENTS_HASH


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_auth_success(self, create_new_user, create_order_ingredients):
        with allure.step("Проверить, что пользователь создан"):
            assert create_new_user is not None
            assert create_new_user.get('accessToken') is not None
        with allure.step("Проверить, что ингредиенты найдены"):
            assert create_order_ingredients is not None
            assert len(create_order_ingredients) == 2
            assert create_order_ingredients[0] is not None
            assert create_order_ingredients[1] is not None
        
        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}
        payload = {"ingredients": create_order_ingredients}

        with allure.step("Отправить запрос на создание заказа"):
            response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers, json=payload)

        with allure.step("Проверить статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить, что success = True"):
            assert response.json()["success"] is True
        with allure.step("Проверить, что в ответе есть поле 'name'"):
            assert "name" in response.json()
        with allure.step("Проверить, что в ответе есть поле 'order' и в нём 'number'"):
            assert "order" in response.json() and "number" in response.json()["order"]

    @allure.title("Создание заказа неавторизованным пользователем")
    def test_create_order_unauth_success(self, create_order_ingredients):
        with allure.step("Проверить, что ингредиенты найдены"):
            assert create_order_ingredients is not None
            assert len(create_order_ingredients) == 2
            assert create_order_ingredients[0] is not None
            assert create_order_ingredients[1] is not None
        
        payload = {"ingredients": create_order_ingredients}
        with allure.step("Отправить запрос на создание заказа без авторизации"):
            response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=payload)

        with allure.step("Проверить статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить, что success = True"):
            assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients_fails(self, create_new_user):
        with allure.step("Проверить, что пользователь создан"):
            assert create_new_user is not None
            assert create_new_user.get('accessToken') is not None

        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}
        payload = {"ingredients": []}
        with allure.step("Отправить запрос на создание заказа без ингредиентов"):
            response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers, json=payload)

        with allure.step("Проверить статус ответа 400"):
            assert response.status_code == 400
        with allure.step("Проверить, что success = False"):
            assert response.json()["success"] is False
        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == ERROR_NO_INGREDIENTS

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_ingredient_hash_fails(self, create_new_user):
        with allure.step("Проверить, что пользователь создан"):
            assert create_new_user is not None
            assert create_new_user.get('accessToken') is not None

        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}
        payload = {"ingredients": INVALID_INGREDIENTS_HASH}
        with allure.step("Отправить запрос на создание заказа с неверным хешем ингредиента"):
            response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers, json=payload)

        with allure.step("Проверить статус ответа 500"):
            assert response.status_code == 500