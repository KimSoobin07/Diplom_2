import allure
import pytest
import requests
from data import ErrorMessages
from urls import Urls


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_existing_user_success(self, created_user):
        user_data, _ = created_user
        payload = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = requests.post(Urls.LOGIN, json=payload)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "accessToken" in body

    @allure.title("Вход с неверным логином или паролем")
    @pytest.mark.parametrize(
        "wrong_email, wrong_password",
        [
            ("nonexistent_user_12345@example.com", None),
            (None, "WrongPassword123!"),
        ]
    )
    def test_login_with_invalid_credentials_returns_401(self, created_user, wrong_email, wrong_password):
        user_data, _ = created_user
        payload = {
            "email": wrong_email if wrong_email else user_data["email"],
            "password": wrong_password if wrong_password else user_data["password"]
        }
        response = requests.post(Urls.LOGIN, json=payload)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == ErrorMessages.INCORRECT_CREDENTIALS
