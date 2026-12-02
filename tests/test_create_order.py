import allure
import requests
from data import ErrorMessages
from urls import Urls


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized_with_ingredients_success(self, created_user, valid_ingredients):
        _, token = created_user
        headers = {"Authorization": token}
        payload = {"ingredients": valid_ingredients}

        response = requests.post(Urls.ORDERS, json=payload, headers=headers)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации с ингредиентами")
    def test_create_order_unauthorized_with_ingredients_success(self, valid_ingredients):
        payload = {"ingredients": valid_ingredients}

        response = requests.post(Urls.ORDERS, json=payload)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_returns_400(self, created_user):
        _, token = created_user
        headers = {"Authorization": token}

        response = requests.post(Urls.ORDERS, json={"ingredients": []}, headers=headers)

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == ErrorMessages.NO_INGREDIENTS_PROVIDED

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_ingredient_hash_returns_500(self, created_user):
        _, token = created_user
        headers = {"Authorization": token}
        payload = {"ingredients": ["invalid_hash_1234567890"]}

        response = requests.post(Urls.ORDERS, json=payload, headers=headers)

        assert response.status_code == 500
