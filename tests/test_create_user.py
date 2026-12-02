import allure
import pytest
import requests
from data import ErrorMessages
from urls import Urls


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, user_data):
        response = requests.post(Urls.REGISTER, json=user_data)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "accessToken" in body

        token = body.get("accessToken")
        if token:
            requests.delete(Urls.USER, headers={"Authorization": token})

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_duplicate_user_returns_403(self, created_user):
        existing_data, _ = created_user
        response = requests.post(Urls.REGISTER, json=existing_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == ErrorMessages.USER_ALREADY_EXISTS

    @allure.title("Создание пользователя без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_returns_403(self, user_data, missing_field):
        payload = user_data.copy()
        payload.pop(missing_field)

        response = requests.post(Urls.REGISTER, json=payload)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == ErrorMessages.REQUIRED_FIELDS_MISSING
