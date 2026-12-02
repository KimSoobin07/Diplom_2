import pytest
import requests
from data import generate_user_data
from urls import Urls


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def created_user(user_data):
    response = requests.post(Urls.REGISTER, json=user_data)
    token = response.json().get("accessToken")
    yield user_data, token
    if token:
        requests.delete(Urls.USER, headers={"Authorization": token})


@pytest.fixture
def valid_ingredients():
    response = requests.get(Urls.INGREDIENTS)
    items = response.json().get("data", [])
    return [items[0]["_id"], items[1]["_id"]]
