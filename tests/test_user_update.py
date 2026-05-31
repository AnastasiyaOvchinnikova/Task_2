import allure
import pytest
import requests
from test_data import BASE_URL, USER_ENDPOINT, ERROR_UNAUTHORISED


@allure.feature("Изменение данных пользователя")
class TestUserUpdate:

    @allure.title("Изменение данных авторизованного пользователя")
    @pytest.mark.parametrize("field_to_update, new_value", [
        ("name", "NEW_NAME"),
        ("email", "new_test@email.com"),
    ])
    def test_update_auth_user_data_success(self, create_new_user, field_to_update, new_value):
        user_data = create_new_user
        headers = {'Authorization': user_data['accessToken']}
        update_payload = {field_to_update: new_value}

        response = requests.patch(f"{BASE_URL}{USER_ENDPOINT}", headers=headers, json=update_payload)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"][field_to_update] == new_value

    @allure.title("Изменение данных неавторизованного пользователя")
    def test_update_unauth_user_fails(self, create_new_user):
        update_payload = {"name": "NEW_NAME"}
        response = requests.patch(f"{BASE_URL}{USER_ENDPOINT}", json=update_payload)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == ERROR_UNAUTHORISED