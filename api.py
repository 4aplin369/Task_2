import requests
import src.data as d

from allure import step


# class Api:
@step("Создание пользователя")
# @staticmethod
def create_user(email, password, name):
    payload = {"email": email, "password": password, "name": name}

    response = requests.post(
        d.CREATE_USER_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )

    return response


@step("Получение токена")
# @staticmethod
def get_token(response):
    # print(f"Status code: {response.status_code}")
    # print(f"Response text: {response.text}")  # Посмотрим, что возвращает сервер
    # print(f"Response headers: {response.headers}")

    full_token = response.json()["accessToken"]
    token = full_token.split(" ")[1]
    # print(token)
    return token


@step("Создание пользователя")
# @staticmethod
def create_user_with_payload(payload):
    response = requests.post(
        d.CREATE_USER_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
    )
    return response


@step("Удаление пользователя")
# @staticmethod
def delete_user(token):
    r = requests.delete(
        d.DELETE_USER_URL,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    return r.text


# @step("Логин курьера")
# @staticmethod
# def login_courier(self, login, password):
#     payload = {"login": login, "password": password}
#     response = requests.post(
#         d.LOGIN_COURIER_URL,
#         json=payload,
#         headers={"Content-Type": "application/json"},
#     )
#     return response

# @step("Логин курьера")
# @staticmethod
# def login_courier_with_payload(self, payload):
#     response = requests.post(
#         d.LOGIN_COURIER_URL,
#         json=payload,
#         headers={"Content-Type": "application/json"},
#     )
#     return response

# @step("Создание заказа")
# @staticmethod
# def create_order(self, order_data):
#     response = requests.post(
#         d.CREATE_ORDER_URL,
#         json=order_data,
#         headers={"Content-Type": "application/json"},
#     )
#     return response

# @step("Получение списка заказов")
# @staticmethod
# def get_orders_list(self):
#     response = requests.get(
#         d.ORDERS_LIST_URL, headers={"Content-Type": "application/json"}
#     )
#     return response
