import allure
import pytest
import requests

from data import InvalidData, Messages, StatusCodes
from urls import Urls


@allure.epic('API Stellar Burgers')
@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Заказ с авторизацией создаётся успешно')
    def test_create_order_with_authorization_returns_ok(self, registered_user, ingredients):
        _, access_token = registered_user

        response = requests.post(
            Urls.ORDERS,
            json={'ingredients': ingredients[:2]},
            headers={'Authorization': access_token}
        )

        with allure.step('Проверяем код ответа и успешность'):
            assert response.status_code == StatusCodes.OK
            assert response.json()['success'] is True

    @allure.title('Заказ без авторизации не создаётся')
    @pytest.mark.xfail(
        reason='Дефект сервиса: заказ создаётся без токена, хотя по документации '
               'требуется авторизация и ожидается 401 You should be authorised'
    )
    def test_create_order_without_authorization_returns_unauthorized(self, ingredients):
        response = requests.post(Urls.ORDERS, json={'ingredients': ingredients[:2]})

        with allure.step('Проверяем код ответа и сообщение об ошибке'):
            assert response.status_code == StatusCodes.UNAUTHORIZED
            assert response.json()['message'] == Messages.UNAUTHORISED

    @allure.title('Заказ с ингредиентами возвращает номер заказа')
    def test_create_order_with_ingredients_returns_order_number(self, registered_user, ingredients):
        _, access_token = registered_user

        response = requests.post(
            Urls.ORDERS,
            json={'ingredients': ingredients[:3]},
            headers={'Authorization': access_token}
        )

        with allure.step('Проверяем, что в ответе есть номер заказа'):
            assert response.status_code == StatusCodes.OK
            assert response.json()['order']['number'] > 0

    @allure.title('Заказ без ингредиентов возвращает ошибку')
    def test_create_order_without_ingredients_returns_bad_request(self, registered_user):
        _, access_token = registered_user

        response = requests.post(
            Urls.ORDERS,
            json={'ingredients': []},
            headers={'Authorization': access_token}
        )

        with allure.step('Проверяем код ответа и сообщение об ошибке'):
            assert response.status_code == StatusCodes.BAD_REQUEST
            assert response.json()['message'] == Messages.INGREDIENTS_REQUIRED

    @allure.title('Заказ с неверным хешем ингредиентов возвращает ошибку сервера')
    def test_create_order_with_invalid_ingredient_hash_returns_server_error(self, registered_user):
        _, access_token = registered_user

        response = requests.post(
            Urls.ORDERS,
            json={'ingredients': InvalidData.INGREDIENT_HASH},
            headers={'Authorization': access_token}
        )

        with allure.step('Проверяем код ответа'):
            assert response.status_code == StatusCodes.SERVER_ERROR
            