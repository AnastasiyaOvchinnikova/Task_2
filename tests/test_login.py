import allure
import pytest
import requests
from test_data import BASE_URL, LOGIN_ENDPOINT, ERROR_AUTH_FAILED


@allure.feature("Авторизация пользователя")
class TestLogin:

    @allure.title("Логин существующего пользователя")
    def test_login_existing_user_success(self, create_new_user):
        user_data = create_new_user
        login_payload = {"email": user_data["email"], "password": user_data["password"]}
        response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_payload)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert response.json()["user"]["email"] == user_data["email"]

    @allure.title("Логин с неверным логином или паролем")
    @pytest.mark.parametrize("field_to_change", ["email", "password"])
    def test_login_with_invalid_credentials_fails(self, create_new_user, field_to_change):
        user_data = create_new_user
        login_payload = {"email": user_data["email"], "password": user_data["password"]}
        login_payload[field_to_change] += "_WRONG"

        response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_payload)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == ERROR_AUTH_FAILED