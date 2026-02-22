import requests
import allure
import pytest
import json
import tests.paths as paths

class TestCreateOrder:
    order = [{
    "firstName": "Тестовый1",
    "lastName": "Тест1",
    "address": "Черкизизовская, 37-20",
    "metroStation": 8,
    "phone": "+79002149632",
    "rentTime": 3,
    "deliveryDate": "2027-05-01",
    "comment": "Не торопитесь с доставкой",
    "color": [
        "BLACK"
    ]
},
{
    "firstName": "Тестовый",
    "lastName": "Тест",
    "address": "Черкизизовская, 25-12",
    "metroStation": 5,
    "phone": "+79007553535",
    "rentTime": 2,
    "deliveryDate": "2026-05-01",
    "comment": "Очень хочется кататься",
    "color": [
        "BLACK",
        "GREY"
    ]
},
{
    "firstName": "Тестовый2",
    "lastName": "Тест2",
    "address": "Черкизизовская, 22-18",
    "metroStation": 10,
    "phone": "+79001287455",
    "rentTime": 7,
    "deliveryDate": "2027-01-01",
    "comment": "комментарий"
}]
    @allure.title('Проверка создания заказа')
    @pytest.mark.parametrize('order', order)
    def test_create_order_positive_result(self, order):
        order_string = json.dumps(order)
        response = requests.post(paths.CREATE_ORDER_URL, data=order_string)
        r = response.json()
                
        assert 201 == response.status_code
        assert 'track' in r and type(r['track']) == int
