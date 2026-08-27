import allure
import pytest

from data import Messages, StatusCodes, TestData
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

        with allure.step('Проверяем код ответа и наличие токена'):
            assert response.status_code == StatusCodes.OK
            assert response.json()['success'] is True
            assert response.json()['accessToken'].startswith('Bearer ')

    @allure.title('Вход с неверным логином и паролем возвращает ошибку')
    @pytest.mark.parametrize('wrong_email, wrong_password', [
        (True, False),
        (False, True),
        (True, True),
    ], ids=['неверный логин', 'неверный пароль', 'неверные логин и пароль'])
    def test_login_with_invalid_credentials_returns_unauthorized(
            self, registered_user, wrong_email, wrong_password):
        user_data, _ = registered_user

        credentials = {
            'email': TestData.INVALID_EMAIL if wrong_email else user_data['email'],
            'password': TestData.INVALID_PASSWORD if wrong_password else user_data['password']
        }

        response = login_user(credentials)

        with allure.step('Проверяем код ответа и сообщение об ошибке'):
            assert response.status_code == StatusCodes.UNAUTHORIZED
            assert response.json()['message'] == Messages.INCORRECT_CREDENTIALS