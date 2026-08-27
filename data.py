class Messages:
    USER_ALREADY_EXISTS = 'User already exists'
    REQUIRED_FIELDS = 'Email, password and name are required fields'
    INCORRECT_CREDENTIALS = 'email or password are incorrect'
    INGREDIENTS_REQUIRED = 'Ingredient ids must be provided'
    UNAUTHORISED = 'You should be authorised'


class StatusCodes:
    OK = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    SERVER_ERROR = 500


class TestData:
    INVALID_EMAIL = 'not-existing-user@yandex.ru'
    INVALID_PASSWORD = 'wrong_password_12345'
    INVALID_INGREDIENT_HASH = ['61c0c5a71d1f82001bdaaa6d_invalid']