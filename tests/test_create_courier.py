import pytest
import allure

from data import ExpectedValueForCreateCourier as EVCreateCourier
from methods.courier_methods import CourierMethods


class TestCreateCourier:
    @allure.title('Проверка успешного создания курьера')
    @allure.description('Проверяется тело и код ответа')
    def test_create_courier_success(self, courier_body):
        body = courier_body.create_courier_body

        response = CourierMethods.create_courier(body)

        assert response.status_code == 201
        assert response.json() == EVCreateCourier.expected_body_successfully_created_courier

    @allure.title('Проверка на невозможность создания двух одинаковых курьеров')
    @allure.description('Проверяется тело и код ответа')
    def test_cannot_create_duplicate_courier(self, courier_body):
        body = courier_body.create_courier_body
        CourierMethods.create_courier(body)
        
        with allure.step('Повторное создания курьера с теми же данными'):
            response = CourierMethods.create_courier(body)

        assert response.status_code == 409
        assert response.json() == EVCreateCourier.expected_body_duplicate_login

    @allure.title('Проверка на невозможность создания курьера, если нет обязательного поля {key}')
    @allure.description('Проверяется тело и код ответа')
    @pytest.mark.parametrize('key', ['login', 'password'])
    def test_missing_login_or_password_returns_error(self, key, courier_body):
        body = courier_body.create_courier_body
        del body[key]

        response = CourierMethods.create_courier(body)
        
        assert response.status_code == 400
        assert response.json() == EVCreateCourier.expected_body_missing_login_or_password

    @allure.title('Проверка создания курьера с существующим логином')
    @allure.description('Проверяется тело и код ответа')
    def test_create_courier_with_existing_login_returns_error(self, courier_body):
        body = courier_body.create_courier_body
        CourierMethods.create_courier(body)
        body['password'] = body['login']

        with allure.step('Повторное создания курьера с существующим логином'):
            response = CourierMethods.create_courier(body)

        assert response.status_code == 409
        assert response.json() == EVCreateCourier.expected_body_duplicate_login
