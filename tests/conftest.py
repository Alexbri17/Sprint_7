import pytest
import allure

from data import DataForCourier, DataForOrder
from generators import generate_courier_body, generate_order_body
from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods


def delete_courier(courier):
    with allure.step('Получение id курьера для удаления тестового курьера'):
        response_login = CourierMethods.login_courier(courier.login_courier_body)

        if response_login.status_code == 200:
            id_courier = str(response_login.json()['id'])

            with allure.step('Удаление тестового курьера'):
                CourierMethods.delete_courier(id_courier=id_courier)

def cancel_order(track_order):
    if track_order is not None:
        with allure.step('Отмена тестового заказа'):
            OrderMethods.cancel_order(track_order=track_order)

@pytest.fixture()
def courier_body(delete_test_courier_body=delete_courier):
    body = generate_courier_body()
    courier = DataForCourier(login=body['login'], password=body['password'], first_name=body['firstName'])

    yield courier

    delete_test_courier_body(courier=courier)

@pytest.fixture()
def create_courier(courier_body):
    courier = courier_body
    CourierMethods.create_courier(courier.create_courier_body)

    yield courier

@pytest.fixture()
def id_courier(create_courier):
    courier = create_courier
    response = CourierMethods.login_courier(courier.login_courier_body)
    id_courier = str(response.json()['id'])

    yield id_courier

@pytest.fixture()
def order_body(cancel_test_order=cancel_order):
    body = generate_order_body()
    order = DataForOrder(
        first_name=body['firstName'],
        last_name=body['lastName'],
        address=body['address'],
        metro_station=body['metroStation'],
        phone=body['phone'],
        rent_time=body['rentTime'],
        delivery_date=body['deliveryDate'],
        comment=body['comment'],
        color=body['color']
    )

    yield order

    cancel_test_order(order.track_order)

@pytest.fixture()
def track_order(order_body):
    order = order_body
    response = OrderMethods.create_order(order.create_order_body)
    track_number = str(response.json()['track'])
    order.add_track_order(track_order=track_number)

    yield track_number

@pytest.fixture()
def id_order(track_order):
    response = OrderMethods.get_order_by_track(track_order=track_order)
    id_order = str(response.json()['order']['id'])

    yield id_order
