import random
import string

import allure
import requests

from urls import Urls


def generate_random_string(length: int) -> str:
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def generate_user_data() -> dict:
    return {
        'email': f'{generate_random_string(10)}@yandex.ru',
        'password': generate_random_string(12),
        'name': generate_random_string(8)
    }


@allure.step('Отправить запрос на создание пользователя')
def register_user(user_data: dict):
    return requests.post(Urls.REGISTER, json=user_data)


@allure.step('Отправить запрос на авторизацию пользователя')
def login_user(credentials: dict):
    return requests.post(Urls.LOGIN, json=credentials)


@allure.step('Отправить запрос на удаление пользователя')
def delete_user(access_token: str):
    return requests.delete(Urls.USER, headers={'Authorization': access_token})


@allure.step('Отправить запрос на получение списка ингредиентов')
def get_ingredients_response():
    return requests.get(Urls.INGREDIENTS)


def get_ingredients() -> list:
    response = get_ingredients_response()
    return [item['_id'] for item in response.json()['data']]


@allure.step('Отправить запрос на создание заказа с авторизацией')
def create_order_with_auth(ingredients: list, access_token: str):
    return requests.post(
        Urls.ORDERS,
        json={'ingredients': ingredients},
        headers={'Authorization': access_token}
    )


@allure.step('Отправить запрос на создание заказа без авторизации')
def create_order_without_auth(ingredients: list):
    return requests.post(Urls.ORDERS, json={'ingredients': ingredients})