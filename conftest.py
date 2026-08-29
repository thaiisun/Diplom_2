import pytest

from helpers import generate_user_data, register_user, delete_user, get_ingredients


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def registered_user(user_data):
    response = register_user(user_data)
    access_token = response.json().get('accessToken')

    yield user_data, access_token

    if access_token:
        delete_user(access_token)


@pytest.fixture
def ingredients():
    return get_ingredients()