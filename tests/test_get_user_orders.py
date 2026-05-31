import allure
import requests
from test_data import BASE_URL, ORDERS_ENDPOINT, ERROR_UNAUTHORISED


@allure.feature("Получение заказов пользователя")
class TestGetUserOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_user_orders_auth_success(self, create_new_user):
        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}

        response = requests.get(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_user_orders_unauth_fails(self):
        response = requests.get(f"{BASE_URL}{ORDERS_ENDPOINT}")

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == ERROR_UNAUTHORISED