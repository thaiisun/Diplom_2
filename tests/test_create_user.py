import allure
import pytest

from data import Messages, StatusCodes
from helpers import register_user, delete_user


@allure.epic('API Stellar Burgers')
@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Уникальный пользователь успешно создаётся')
    def test_create_unique_user_returns_ok(self, user_data):
        response = register_user(user_data)
        delete_user(response.json()['accessToken'])

        assert response.status_code == StatusCodes.OK, 'Код ответа не 200'
        assert response.json()['success'] is True, 'Поле success не True'
        assert response.json()['user']['email'] == user_data['email'], 'Email в ответе не совпадает'

    @allure.title('Повторное создание пользователя возвращает ошибку')
    def test_create_already_registered_user_returns_forbidden(self, registered_user):
        user_data, _ = registered_user

        response = register_user(user_data)

        assert response.status_code == StatusCodes.FORBIDDEN, 'Код ответа не 403'
        assert response.json()['message'] == Messages.USER_ALREADY_EXISTS, 'Текст ошибки не совпадает'

    @allure.title('Создание пользователя без обязательного поля возвращает ошибку')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_without_required_field_returns_forbidden(self, user_data, missing_field):
        del user_data[missing_field]

        response = register_user(user_data)

        assert response.status_code == StatusCodes.FORBIDDEN, 'Код ответа не 403'
        assert response.json()['message'] == Messages.REQUIRED_FIELDS, 'Текст ошибки не совпадает'