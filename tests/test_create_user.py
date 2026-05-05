import allure
import api
import pytest

from src import data as d
from helpers import helpers as h


class TestCreateUser:
    @allure.title("Создание юзера с корректными данными")
    def test_create_unique_user(self):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        response = api.create_user(new_email, new_password, new_name)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 200

        token = api.get_token(response)
        api.delete_user(token)

    @allure.title("Создание юзера который уже зарегистрирован")
    def test_create_user_already_exist(self):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        resp_for_token = api.create_user(new_email, new_password, new_name)
        response = api.create_user(new_email, new_password, new_name)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 403
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.json()["message"] == d.USER_EXIST_TEXT

        token = api.get_token(resp_for_token)
        api.delete_user(token)

    @pytest.mark.parametrize(
        "no_data",
        ["email", "password", "name"],
        ids=["without_email", "without_password", "without_name"],
    )
    @allure.title("Создание пользователя с неполными данными")
    def test_create_user_no_parameter(self, no_data):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        payload = {"email": new_email, "password": new_password, "name": new_name}
        payload.pop(no_data)

        response = api.create_user_with_payload(payload)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 403
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.ERROR_REGISTER_TEXT

    @pytest.mark.parametrize(
        "no_data",
        ["email", "password", "name"],
        ids=["empty_email", "empty_password", "empty_name"],
    )
    @allure.title("Создание пользователя с пустой строкой в данных")
    def test_create_user_empty_string_in_data(self, no_data):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        payload = {"email": new_email, "password": new_password, "name": new_name}
        payload[no_data] = ""

        response = api.create_user_with_payload(payload)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 403
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.ERROR_REGISTER_TEXT


# Создание пользователя:
# создать уникального пользователя;
# создать пользователя, который уже зарегистрирован;
# создать пользователя и не заполнить одно из обязательных полей.
