import allure
import requests
from test_data import BASE_URL, ORDERS_ENDPOINT, ERROR_UNAUTHORISED


@allure.feature("Получение заказов пользователя")
class TestGetUserOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_user_orders_auth_success(self, create_new_user):
        with allure.step("Проверить, что пользователь создан"):
            assert create_new_user is not None
            assert create_new_user.get('accessToken') is not None

        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}

        with allure.step("Отправить запрос на получение заказов"):
            response = requests.get(f"{BASE_URL}{ORDERS_ENDPOINT}", headers=headers)

        with allure.step("Проверить статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить, что success = True"):
            assert response.json()["success"] is True
        with allure.step("Проверить, что в ответе есть поле 'orders'"):
            assert "orders" in response.json()
        with allure.step("Проверить, что 'orders' - это список"):
            assert isinstance(response.json()["orders"], list)

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_user_orders_unauth_fails(self):
        with allure.step("Отправить запрос на получение заказов без авторизации"):
            response = requests.get(f"{BASE_URL}{ORDERS_ENDPOINT}")

        with allure.step("Проверить статус ответа 401"):
            assert response.status_code == 401
        with allure.step("Проверить, что success = False"):
            assert response.json()["success"] is False
        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == ERROR_UNAUTHORISED