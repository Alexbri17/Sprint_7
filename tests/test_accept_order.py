import allure

from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods
from data import ExpectedValueForAcceptOrder as EVAcceptOrder


class TestAcceptOrder:
    @allure.title('Проверка успешного принятия заказа')
    @allure.description('Проверяется тело и код ответа')
    def test_accept_order_success(self, id_order, id_courier):
        response = OrderMethods.accept_order(id_order=id_order, id_courier=id_courier)

        assert response.status_code == 200
        assert response.json() == EVAcceptOrder.expected_body_successfully_accept_order
    
    @allure.title('Проверка возврата ошибки если не передать id курьера')
    @allure.description('Проверяется тело и код ответа')
    def test_accept_order_without_id_courier_returns_error(self, id_order):
        response = OrderMethods.accept_order(id_order=id_order, id_courier='')

        assert response.status_code == 400
        assert response.json() == EVAcceptOrder.expected_body_accept_order_without_id_courier_or_id_order
    
    @allure.title('Проверка возврата ошибки если не передать id заказа')
    @allure.description('Проверяется тело и код ответа')
    def test_accept_order_without_id_order_returns_error(self, id_courier):
        response = OrderMethods.accept_order(id_order='', id_courier=id_courier)

        assert response.status_code == 400
        assert response.json() == EVAcceptOrder.expected_body_accept_order_without_id_courier_or_id_order

    @allure.title('Проверка возврата ошибки если передать неверный id курьера')
    @allure.description('Проверяется тело и код ответа')
    def test_accept_order_with_non_existent_id_courier_returns_error(self, id_order):
        response = OrderMethods.accept_order(id_order=id_order, id_courier='0000')

        assert response.status_code == 404
        assert response.json() == EVAcceptOrder.expected_body_accept_order_with_non_existent_id_courier

    @allure.title('Проверка возврата ошибки если передать неверный id заказа')
    @allure.description('Проверяется тело и код ответа')
    def test_accept_order_with_non_existent_id_order_returns_error(self, id_courier):
        response = OrderMethods.accept_order(id_order='0000', id_courier=id_courier)

        assert response.status_code == 404
        assert response.json() == EVAcceptOrder.expected_body_accept_order_with_non_existent_id_order
