import allure
import pytest
import requests
from test_data import BASE_URL, REGISTER_ENDPOINT, ERROR_USER_EXISTS, ERROR_MISSING_FIELDS
from helpers import generate_new_user_data


@allure.feature("Регистрация пользователя")
class TestRegister:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self):
        user_data = generate_new_user_data()
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert response.json()["user"]["email"] == user_data["email"]
        assert response.json()["user"]["name"] == user_data["name"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_fails(self, create_new_user):
        user_data = create_new_user
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == ERROR_USER_EXISTS

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field_fails(self, missing_field):
        user_data = generate_new_user_data()
        del user_data[missing_field]
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == ERROR_MISSING_FIELDS