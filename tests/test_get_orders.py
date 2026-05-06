import allure
import api

from src import data as d
from helpers import helpers as h


class TestCreateOrder:
    @allure.title("Получение заказов юзера без авторизации")
    def test_get_orders_without_auth(self):
        r = api.get_user_orders_list_no_auth()

        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert r.text == d.NO_AUTH_ERROR_TEXT
        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert r.status_code == 401

    @allure.title("Получение заказов юзера с авторизацией")
    def test_get_orders_with_auth(self):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        resp_for_delete = api.create_user(new_email, new_password, new_name)
        token = api.get_token(resp_for_delete)

        payload = h.get_random_ingredients()

        api.create_order_with_auth(token, payload)

        r = api.get_user_orders_list_with_auth(token)

        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            for i in payload["ingredients"]:
                assert i in r.text

        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert r.status_code == 200

        h.get_token_and_delete_user(resp_for_delete)
