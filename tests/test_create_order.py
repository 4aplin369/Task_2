import allure
import api

from src import data as d
from helpers import helpers as h


class TestCreateOrder:
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        payload = h.get_random_ingredients()

        r = api.create_order(payload)
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert d.ORDER_CREATED_TEXT in r.text
        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert r.status_code == 200

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        resp_for_delete = api.create_user(new_email, new_password, new_name)
        token = api.get_token(resp_for_delete)

        payload = h.get_random_ingredients()

        r = api.create_order_with_auth(token, payload)
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert d.ORDER_CREATED_TEXT in r.text
        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert r.status_code == 200

        h.get_token_and_delete_user(resp_for_delete)

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self):
        payload = []

        r = api.create_order(payload)
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert r.text == d.ORDER_CREATE_ERROR_TEXT
        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert r.status_code == 400

    @allure.title("Создание заказа с некорректными ингредиентами")
    def test_create_order_incorrect_ingredients(self):
        payload = {
            "ingredients": [
                f"{h.generate_random_string(10)}",
                f"{h.generate_random_string(10)}",
            ]
        }

        r = api.create_order(payload)
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert d.SERVER_ERROR_TEXT in r.text
        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert r.status_code == 500
