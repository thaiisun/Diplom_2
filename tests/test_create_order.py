import allure
import pytest

from data import InvalidData, Messages, StatusCodes
from helpers import create_order_with_auth, create_order_without_auth


@allure.epic('API Stellar Burgers')
@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Заказ с авторизацией создаётся успешно')
    def test_create_order_with_authorization_returns_ok(self, registered_user, ingredients):
        _, access_token = registered_user

        response = create_order_with_auth(ingredients[:2], access_token)

        assert response.status_code == StatusCodes.OK, 'Код ответа не 200'
        assert response.json()['success'] is True, 'Поле success не True'

    @allure.title('Заказ без авторизации не создаётся')
    @pytest.mark.xfail(
        reason='Дефект сервиса: заказ создаётся без токена, хотя по документации '
               'требуется авторизация и ожидается 401 You should be authorised'
    )
    def test_create_order_without_authorization_returns_unauthorized(self, ingredients):
        response = create_order_without_auth(ingredients[:2])

        assert response.status_code == StatusCodes.UNAUTHORIZED, 'Код ответа не 401'
        assert response.json()['message'] == Messages.UNAUTHORISED, 'Текст ошибки не совпадает'

    @allure.title('Заказ с ингредиентами возвращает номер заказа')
    def test_create_order_with_ingredients_returns_order_number(self, registered_user, ingredients):
        _, access_token = registered_user

        response = create_order_with_auth(ingredients[:3], access_token)

        assert response.status_code == StatusCodes.OK, 'Код ответа не 200'
        assert response.json()['order']['number'] > 0, 'Номер заказа не получен'

    @allure.title('Заказ без ингредиентов возвращает ошибку')
    def test_create_order_without_ingredients_returns_bad_request(self, registered_user):
        _, access_token = registered_user

        response = create_order_with_auth([], access_token)

        assert response.status_code == StatusCodes.BAD_REQUEST, 'Код ответа не 400'
        assert response.json()['message'] == Messages.INGREDIENTS_REQUIRED, 'Текст ошибки не совпадает'

    @allure.title('Заказ с неверным хешем ингредиентов возвращает ошибку сервера')
    def test_create_order_with_invalid_ingredient_hash_returns_server_error(self, registered_user):
        _, access_token = registered_user

        response = create_order_with_auth(InvalidData.INGREDIENT_HASH, access_token)

        assert response.status_code == StatusCodes.SERVER_ERROR, 'Код ответа не 500'