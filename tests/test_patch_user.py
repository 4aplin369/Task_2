import pytest
import allure
import src.data as d
import api
from helpers import helpers as h


class TestPatchUser:
    @pytest.mark.parametrize(
        "no_data",
        ["", "email", "name"],
        ids=["both_email_name", "email", "name"],
    )
    @allure.title("Изменение данных юзера с авторизацией")
    def test_patch_user_with_auth(self, no_data):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        resp_for_delete = api.create_user(new_email, new_password, new_name)
        token = api.get_token(resp_for_delete)
        payload = {"email": new_email + "1", "name": new_name + "a"}

        if no_data:
            payload.pop(no_data)
    
        response = api.patch_user_with_payload(token, payload)
    
        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 200
    
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            user_data = response.json()["user"]
        
        if "email" in payload:
            assert user_data["email"] == payload["email"]
        else:
            assert user_data["email"] == new_email
        
        if "name" in payload:
            assert user_data["name"] == payload["name"]
        else:
            assert user_data["name"] == new_name

        h.get_token_and_delete_user(resp_for_delete)

    
    @pytest.mark.parametrize(
        "no_data",
        ["", "email", "name"],
        ids=["both_email_name", "email", "name"],
    )
    @allure.title("Изменение данных юзера без авторизации")
    def test_patch_user_without_auth(self, no_data):
        new_email = h.get_fake_email()
        new_password = h.get_fake_password()
        new_name = h.get_fake_name()

        resp_for_delete = api.create_user(new_email, new_password, new_name)
        token = api.get_token(resp_for_delete)
        payload = {"email": new_email + "1", "name": new_name + "a"}

        if no_data:
            payload.pop(no_data)
    
        response = api.patch_user_with_payload_without_token(payload)
    
        with allure.step(d.ALLURE_RESULT_CORRECT_CODE):
            assert response.status_code == 401
    
        with allure.step(d.ALLURE_RESULT_CORRECT_TEXT):
            assert response.text == d.PATCH_USER_ERROR_TEXT

        h.get_token_and_delete_user(resp_for_delete)


# {"email": "ab123@test.com", "name": "Anna"}


# Изменение данных пользователя:
# с авторизацией,
# без авторизации,
# Для обеих ситуаций нужно проверить, что любое поле можно изменить.
# Для неавторизованного пользователя — ещё и то, что система вернёт ошибку.
