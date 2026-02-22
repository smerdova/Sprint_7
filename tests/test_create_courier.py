import random
import allure
import requests
import tests.paths as paths

class TestCreateCourier:
    login = None
    password = None
    firstName = None

    @classmethod
    def setup_class(cls):
        cls.login = f"courier{random.randint(1, 999999999)}"
        cls.password = f"password{random.randint(1, 999999999)}"
        cls.firstName = f"name{random.randint(1, 999999999)}"

    @allure.title('Проверка успешного создания учетной записи курьера')
    def test_create_courier_positive_result(self):
        payload = {
            "login": self.login, 
            "password": self.password, 
            "firstName": self.firstName
            }
        response = requests.post(paths.COURIER_URL, data=payload)
                
        assert 201 == response.status_code
        assert {"ok": True} == response.json()

    @allure.title('Проверка отправки запроса без логина')    
    def test_create_courier_without_login_negative_result(self):
        payload = {
            "login": "", 
            "password": self.password, 
            "firstName": self.firstName
            }
        response = requests.post(paths.COURIER_URL, data=payload)
                
        assert 400 == response.status_code
        assert {"code":400, "message":"Недостаточно данных для создания учетной записи"} == response.json()

    @allure.title('Проверка отправки запроса без пароля')    
    def test_create_courier_without_password_negative_result(self):
        payload = {
            "login": self.login, 
            "password": "", 
            "firstName": self.firstName
            }
        response = requests.post(paths.COURIER_URL, data=payload)
                
        assert 400 == response.status_code
        assert {"code":400, "message":"Недостаточно данных для создания учетной записи"} == response.json()

    @allure.title('Проверка отправки запроса с повторяющемся логином')
    def test_create_repeat_courier_already_used_result(self):
        payload = {
            "login": self.login, 
            "password": self.password, 
            "firstName": self.firstName
            }
        requests.post(paths.COURIER_URL, data=payload)
        response_repeat = requests.post(paths.COURIER_URL, data=payload)
                
        assert 409 == response_repeat.status_code
        assert {"code":409, "message":"Этот логин уже используется. Попробуйте другой."} == response_repeat.json()

    @classmethod
    def teardown_class(cls):
        if cls.login == None or cls.password == None:
            return
        login_pass = {}
        login_pass['login'] = cls.login
        login_pass['password'] = cls.password
        response_login = requests.post(paths.LOGIN_URL, data=login_pass)
        r = response_login.json()
        id = r.get('id')
        if id != None:
            requests.delete(paths.COURIER_URL + "/" + str(id))
