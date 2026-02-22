import pytest
import tests.paths as paths
import requests
import random
import string

@pytest.fixture
def new_courier():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(paths.COURIER_URL, data=payload)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    yield login_pass

    #логинимся, чтобы получить идентификатор и удаляем курьера
    login = {
            "login": login, 
            "password": password
            }
    response = requests.post(paths.LOGIN_URL, data=login)
    r = response.json()
    requests.delete(paths.COURIER_URL + "/" + str(r.get('id')))
