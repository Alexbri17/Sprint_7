import allure

from methods.order_methods import OrderMethods


class TestGetListOrders:
    @allure.title('Проверка успешного получение списка заказов')
    @allure.description('Проверяется тело и код ответа')
    def test_get_list_orders_success(self):
        response = OrderMethods.get_list_orders()
        
        list_orders = response.json()['orders']

        assert response.status_code == 200
        assert isinstance(list_orders, list)
        assert len(list_orders) > 0
