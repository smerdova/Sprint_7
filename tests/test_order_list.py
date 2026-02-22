import requests
import allure
import tests.paths as paths

class TestOrderList:
    @allure.title('Проверка возвращения списка заказа')
    def test_get_order_list_positive_result(self):
        response = requests.get(paths.ORDER_LIST_URL)
        r = response.json()
                
        assert 200 == response.status_code
        assert len(r['orders']) > 0
