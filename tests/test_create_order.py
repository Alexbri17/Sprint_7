import pytest
import allure

from methods.order_methods import OrderMethods


class TestCreateOrder:
    @allure.title('Проверка успешного создания заказа при значение параметра "color" = {value}')
    @allure.description('Проверяется тело и код ответа')
    @pytest.mark.parametrize('value', [['BLACK'], ['GREY'], ['BLACK', 'GREY'], []])
    def test_order_creation_with_optional_colors(self, order_body, value):
        body = order_body.create_order_body
        body['color'] = value

        response = OrderMethods.create_order(body)

        assert response.status_code == 201
        assert "track" in response.json()

        # Сохраняется номер track для удаления тестового заказа
        track_order = str(response.json()['track'])
        order_body.add_track_order(track_order=track_order)
