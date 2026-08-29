import allure
import pytest

from data import InvalidData, Messages, StatusCodes
from helpers import login_user


@allure.epic('API Stellar Burgers')
@allure.feature('Логин пользователя')
class TestLoginUser:

    @allure.title('Вход под существующим пользователем выполняется успешно')
    def test_login_existing_user_returns_ok(self, registered_user):
        user_data, _ = registered_user

        response = login_user({
            'email': user_data['email'],
            'password': user_data['password']
        })

        assert response.status_code == StatusCodes.OK, 'Код ответа не 200'
        assert response.json()['success'] is True, 'Поле success не True'
        assert response.json()['accessToken'].startswith('Bearer '), 'Токен не получен'

    @allure.title('Вход с неверным логином возвращает ошибку')
    def test_login_with_invalid_email_returns_unauthorized(self, registered_user):
        user_data, _ = registered_user

        response = login_user({
            'email': InvalidData.EMAIL,
            'password': user_data['password']
        })

        assert response.status_code == StatusCodes.UNAUTHORIZED, 'Код ответа не 401'
        assert response.json()['message'] == Messages.INCORRECT_CREDENTIALS, 'Текст ошибки не совпадает'

    @allure.title('Вход с неверным паролем возвращает ошибку')
    def test_login_with_invalid_password_returns_unauthorized(self, registered_user):
        user_data, _ = registered_user

        response = login_user({
            'email': user_data['email'],
            'password': InvalidData.PASSWORD
        })

        assert response.status_code == StatusCodes.UNAUTHORIZED, 'Код ответа не 401'
        assert response.json()['message'] == Messages.INCORRECT_CREDENTIALS, 'Текст ошибки не совпадает'

    @allure.title('Вход с неверными логином и паролем возвращает ошибку')
    def test_login_with_invalid_email_and_password_returns_unauthorized(self):
        response = login_user({
            'email': InvalidData.EMAIL,
            'password': InvalidData.PASSWORD
        })

        assert response.status_code == StatusCodes.UNAUTHORIZED, 'Код ответа не 401'
        assert response.json()['message'] == Messages.INCORRECT_CREDENTIALS, 'Текст ошибки не совпадает'