import allure
import pytest
import requests

from data import Messages, StatusCodes
from helpers import register_user, delete_user
from urls import Urls


@allure.epic('API Stellar Burgers')
@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Уникальный пользователь успешно создаётся')
    def test_create_unique_user_returns_ok(self, user_data):
        response = register_user(user_data)

        with allure.step('Проверяем код ответа и тело'):
            assert response.status_code == StatusCodes.OK
            assert response.json()['success'] is True
            assert response.json()['user']['email'] == user_data['email']

        delete_user(response.json()['accessToken'])

    @allure.title('Повторное создание пользователя возвращает ошибку')
    def test_create_already_registered_user_returns_forbidden(self, registered_user):
        user_data, _ = registered_user

        response = register_user(user_data)

        with allure.step('Проверяем код ответа и сообщение об ошибке'):
            assert response.status_code == StatusCodes.FORBIDDEN
            assert response.json()['message'] == Messages.USER_ALREADY_EXISTS

    @allure.title('Создание пользователя без обязательного поля возвращает ошибку')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_without_required_field_returns_forbidden(self, user_data, missing_field):
        del user_data[missing_field]

        response = requests.post(Urls.REGISTER, json=user_data)

        with allure.step('Проверяем код ответа и сообщение об ошибке'):
            assert response.status_code == StatusCodes.FORBIDDEN
            assert response.json()['message'] == Messages.REQUIRED_FIELDS