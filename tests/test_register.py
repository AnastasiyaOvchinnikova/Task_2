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
        
        with allure.step("Проверить, что данные пользователя сгенерированы"):
            assert user_data.get('email') is not None
            assert user_data.get('password') is not None
            assert user_data.get('name') is not None
        
        with allure.step("Отправить запрос на регистрацию нового пользователя"):
            response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)

        with allure.step("Проверить статус ответа 200"):
            assert response.status_code == 200
        with allure.step("Проверить, что success = True"):
            assert response.json()["success"] is True
        with allure.step("Проверить, что в ответе есть 'accessToken'"):
            assert "accessToken" in response.json()
        with allure.step("Проверить email пользователя"):
            assert response.json()["user"]["email"] == user_data["email"]
        with allure.step("Проверить имя пользователя"):
            assert response.json()["user"]["name"] == user_data["name"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_fails(self, create_new_user):
        with allure.step("Проверить, что пользователь создан"):
            assert create_new_user is not None
            assert create_new_user.get('email') is not None
        
        user_data = create_new_user
        with allure.step("Отправить запрос на регистрацию существующего пользователя"):
            response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)

        with allure.step("Проверить статус ответа 403"):
            assert response.status_code == 403
        with allure.step("Проверить, что success = False"):
            assert response.json()["success"] is False
        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == ERROR_USER_EXISTS

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field_fails(self, missing_field):
        user_data = generate_new_user_data()
        del user_data[missing_field]
        with allure.step(f"Отправить запрос на регистрацию без поля '{missing_field}'"):
            response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)

        with allure.step("Проверить статус ответа 403"):
            assert response.status_code == 403
        with allure.step("Проверить, что success = False"):
            assert response.json()["success"] is False
        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == ERROR_MISSING_FIELDS