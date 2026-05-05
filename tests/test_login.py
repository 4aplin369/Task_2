import pytest
import allure
import src.data as d
import api
from helpers import helpers as h


class TestLogin:
    @allure.title("Логин с корректными данными")
    def test_login_correct_data(self):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        api.create_user(new_email, new_password, new_name)

        response = api.login_user(new_email, new_password)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 200
        with allure.step("В ответе получен token"):
            assert response.json().get("accessToken") is not None

        h.get_token_and_delete_user(response)


    @pytest.mark.parametrize(
        "no_data",
        ["email", "password"],
        ids=["without_email", "without_password"],
    )
    @allure.title("Логин с недостающими данными")
    def test_login_no_parameter(self, no_data):

        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()
        resp_for_delete = api.create_user(new_email, new_password, new_name)

        payload = {"email": new_email, "password": new_password}

        payload.pop(no_data)

        response = api.login_user_with_payload(payload)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 401
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.WRONG_DATA_TEXT

        h.get_token_and_delete_user(resp_for_delete)

    @pytest.mark.parametrize(
        "no_data",
        ["email", "password"],
        ids=["empty_email", "empty_password"],
    )
    @allure.title("Логин с пустой строкой в данных")
    def test_login_empty_string_in_data(self, no_data):

        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()
        resp_for_delete = api.create_user(new_email, new_password, new_name)

        payload = {"email": new_email, "password": new_password}

        payload[no_data] = ""

        response = api.login_user_with_payload(payload)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 401
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.WRONG_DATA_TEXT

        h.get_token_and_delete_user(resp_for_delete)


    @allure.title("Логин с несуществующими данными")
    def test_login_user_not_exist(self):
        new_email = h.generate_random_string(8)
        new_password = h.generate_random_string(8)

        response = api.login_user(new_email, new_password)

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 401
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.WRONG_DATA_TEXT
