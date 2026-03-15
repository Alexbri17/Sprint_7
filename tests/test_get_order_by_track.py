import allure

from methods.order_methods import OrderMethods
from data import ExpectedValueForGetOrderByTrack as EVGetOrderByTrack


class TestGetOrderByTrack:
    @allure.title('Проверка успешного получения заказа по track {track_order}')
    @allure.description('Проверяется тело и код ответа')
    def test_get_order_by_track_success(self, track_order):
        response = OrderMethods.get_order_by_track(track_order=track_order)

        assert response.status_code == 200
        assert "order" in response.json()

    @allure.title('Проверка запроса на возврат ошибки без номера заказа')
    @allure.description('Проверяется тело и код ответа')
    def test_get_order_without_track_returns_error(self):
        response = OrderMethods.get_order_by_track(track_order='')

        assert response.status_code == 400
        assert response.json() == EVGetOrderByTrack.expected_body_get_order_without_track

    @allure.title('Проверка запроса на возврат ошибки с несуществующим заказом')
    @allure.description('Проверяется тело и код ответа')
    def test_get_order_with_non_existent_order_returns_error(self):
        response = OrderMethods.get_order_by_track(track_order='0000')

        assert response.status_code == 404
        assert response.json() == EVGetOrderByTrack.expected_body_get_order_with_non_existent_order
