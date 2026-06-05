import allure
import pytest
import requests
from test_data import BASE_URL, LOGIN_ENDPOINT, ERROR_AUTH_FAILED


@allure.feature("Авторизация пользователя")
class TestLogin:

    @allure.title("Логин существующего пользователя")
    def test_login_existing_user_success(self, create_new_user):
        with allure.step("Проверить, что пользователь создан"):
            assert create_new_user is not None
            assert create_new_user.get('email') is not None
            assert create_new_user.get('password') is not None
        
        user_data = create_new_user
        login_payload = {"email": user_data["email"], "password": user_data["password"]}
        with allure.step("Отправить запрос на логин"):
            response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_payload)

        with allure.step("Проверить статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить, что success = True"):
            assert response.json()["success"] is True
        with allure.step("Проверить, что в ответе есть 'accessToken'"):
            assert "accessToken" in response.json()
        with allure.step("Проверить email пользователя"):
            assert response.json()["user"]["email"] == user_data["email"]

    @allure.title("Логин с неверным логином или паролем")
    @pytest.mark.parametrize("field_to_change", ["email", "password"])
    def test_login_with_invalid_credentials_fails(self, create_new_user, field_to_change):
        with allure.step("Проверить, что пользователь создан"):
            assert create_new_user is not None
            assert create_new_user.get('email') is not None
            assert create_new_user.get('password') is not None
        
        user_data = create_new_user
        login_payload = {"email": user_data["email"], "password": user_data["password"]}
        login_payload[field_to_change] += "_WRONG"

        with allure.step(f"Отправить запрос на логин с неверным {field_to_change}"):
            response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_payload)

        with allure.step("Проверить статус ответа 401"):
            assert response.status_code == 401
        with allure.step("Проверить, что success = False"):
            assert response.json()["success"] is False
        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == ERROR_AUTH_FAILED