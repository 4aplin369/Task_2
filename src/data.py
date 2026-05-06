GENERAL_URL = "https://qa-stellarburgers.education-services.ru/api/"
CREATE_USER_URL = GENERAL_URL + "auth/register"
USER_URL = GENERAL_URL + "auth/user"
LOGIN_URL = GENERAL_URL + "auth/login"
INGREDIENTS_URL = GENERAL_URL + "ingredients"
CREATE_ORDER_URL = GENERAL_URL + "orders"


ALLURE_RESULT_CORRECT_CODE = "Код ответа верный"
ALLURE_RESULT_CORRECT_TEXT = "Текст ответа верный"

USER_EXIST_TEXT = "User already exists"
ERROR_REGISTER_TEXT = (
    '{"success":false,"message":"Email, password and name are required fields"}'
)

WRONG_DATA_TEXT = '{"success":false,"message":"email or password are incorrect"}'
PATCH_USER_ERROR_TEXT = '{"success":false,"message":"You should be authorised"}'
ORDER_CREATED_TEXT = '{"success":true,"name":'
ORDER_CREATE_ERROR_TEXT = (
    '{"success":false,"message":"Ingredient ids must be provided"}'
)
SERVER_ERROR_TEXT = "Internal Server Error"
