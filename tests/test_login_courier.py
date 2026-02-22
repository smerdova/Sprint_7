import requests
import allure
import tests.paths as paths

class TestLoginCourier:
    @allure.title('Проверка успешной авторизации курьера')
    def test_login_courier_positive_result(self, new_courier):
        login = {
            "login": new_courier[0], 
            "password": new_courier[1]
            }
        response = requests.post(paths.LOGIN_URL, data=login)
        r = response.json()
                
        assert 200 == response.status_code
        assert 'id' in r and type(r['id']) == int 

    @allure.title('Проверка отправки запроса без логина')
    def test_login_courier_without_login_negative_result(self):
        login = {
            "login": "", 
            "password": "12345"
            }
        response = requests.post(paths.LOGIN_URL, data=login)
                
        assert 400 == response.status_code
        assert {"code": 400,"message": "Недостаточно данных для входа"} == response.json()

    @allure.title('Проверка отправки запроса без пароля')
    def test_login_courier_without_password_negative_result(self):
        login = {
            "login": "courier12345", 
            "password": ""
            }
        response = requests.post(paths.LOGIN_URL, data=login)
                
        assert 400 == response.status_code
        assert {"code": 400,"message": "Недостаточно данных для входа"} == response.json()

    @allure.title('Проверка отправки запроса с несуществующей учетной записью')
    def test_login_courier_account_not_found(self):
        login = {
            "login": "ndhsa14592145874964456987", 
            "password": "2145963"
            }
        response = requests.post(paths.LOGIN_URL, data=login)
                
        assert 404 == response.status_code
        assert {"code": 404,"message": "Учетная запись не найдена"} == response.json()
