import random
import string
import api
from faker import Faker

faker = Faker()


def get_fake_email():
    new_email = faker.email()
    return new_email


def get_fake_password():
    new_password = generate_random_string(10)
    return new_password


def get_fake_name():
    new_name = faker.first_name()
    return new_name


def get_token_and_delete_user(response):
    token = api.get_token(response)
    api.delete_user(token)


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = "".join(random.choice(letters) for i in range(length))
    return random_string


def get_random_bun_id():
    r = api.get_ingredients()
    buns = []
    ingredients = r.json()["data"]

    for ing in ingredients:
        if ing["type"] == "bun":
            buns.append(ing)

    random_bun = random.choice(buns)

    return random_bun["_id"]


def get_random_sauce_id():
    r = api.get_ingredients()
    sauces = []
    ingredients = r.json()["data"]

    for ing in ingredients:
        if ing["type"] == "sauce":
            sauces.append(ing)

    random_bun = random.choice(sauces)

    return random_bun["_id"]


def get_random_main_id():
    r = api.get_ingredients()
    mains = []
    ingredients = r.json()["data"]

    for ing in ingredients:
        if ing["type"] == "sauce":
            mains.append(ing)

    random_bun = random.choice(mains)

    return random_bun["_id"]


def get_random_ingredients():
    payload = {
        "ingredients": [
            f"{get_random_bun_id()}",
            f"{get_random_sauce_id()}",
            f"{get_random_main_id()}",
        ]
    }
    return payload


