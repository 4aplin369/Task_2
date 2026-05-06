import requests
import src.data as d

from allure import step


@step("Создание пользователя")
def create_user(email, password, name):
    payload = {"email": email, "password": password, "name": name}

    response = requests.post(
        d.CREATE_USER_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )

    return response


@step("Получение токена")
def get_token(response):
    full_token = response.json()["accessToken"]
    token = full_token.split(" ")[1]
    return token


@step("Создание пользователя")
def create_user_with_payload(payload):
    response = requests.post(
        d.CREATE_USER_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Удаление пользователя")
def delete_user(token):
    r = requests.delete(
        d.USER_URL,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    return r.text


@step("Логин")
def login_user(email, password):
    payload = {"email": email, "password": password}
    response = requests.post(
        d.LOGIN_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Логин")
def login_user_with_payload(payload):
    response = requests.post(
        d.LOGIN_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Обновление данных юзера")
def patch_user_with_payload(token, payload):
    response = requests.patch(
        d.USER_URL,
        json=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    return response


@step("Попытка обновления данных юзера без токена")
def patch_user_with_payload_without_token(payload):
    response = requests.patch(
        d.USER_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Получение всех ингредиентов")
def get_ingredients():
    response = requests.get(
        d.INGREDIENTS_URL,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Создание заказа без авторизации")
def create_order(payload):
    response = requests.post(
        d.ORDERS_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Создание заказа с авторизацией")
def create_order_with_auth(token, payload):
    response = requests.post(
        d.ORDERS_URL,
        json=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    return response


@step("Получение списка заказов юзера без авторизации")
def get_user_orders_list_no_auth():
    response = requests.get(
        d.ORDERS_URL,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Получение списка заказов юзера с авторизацией")
def get_user_orders_list_with_auth(token):
    response = requests.get(
        d.ORDERS_URL,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    return response
