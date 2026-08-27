import random
import string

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


def register_user(user_data: dict):
    return requests.post(Urls.REGISTER, json=user_data)


def login_user(credentials: dict):
    return requests.post(Urls.LOGIN, json=credentials)


def delete_user(access_token: str):
    return requests.delete(Urls.USER, headers={'Authorization': access_token})


def get_ingredients() -> list:
    response = requests.get(Urls.INGREDIENTS)
    return [item['_id'] for item in response.json()['data']]