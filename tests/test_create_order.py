import allure
import requests
from test_data import BASE_URL, ORDERS_ENDPOINT, ERROR_NO_INGREDIENTS, INVALID_INGREDIENTS_HASH


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_auth_success(self, create_new_user, create_order_ingredients):
        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}
        payload = {"ingredients": create_order_ingredients}

        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers, json=payload)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "name" in response.json()
        assert "order" in response.json() and "number" in response.json()["order"]

    @allure.title("Создание заказа неавторизованным пользователем")
    def test_create_order_unauth_success(self, create_order_ingredients):
        payload = {"ingredients": create_order_ingredients}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=payload)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients_fails(self, create_new_user):
        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}
        payload = {"ingredients": []}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers, json=payload)

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == ERROR_NO_INGREDIENTS

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_ingredient_hash_fails(self, create_new_user):
        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}
        payload = {"ingredients": INVALID_INGREDIENTS_HASH}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers, json=payload)

        assert response.status_code == 500