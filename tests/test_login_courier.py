import pytest
import allure

from data import ExpectedValueForLoginCourier as EVLoginCourier
from methods.courier_methods import CourierMethods


class TestLoginCourier:
    @allure.title('Проверка успешной авторизации курьера')
    @allure.description('Проверяется тело и код ответа')
    def test_login_courier_success(self, create_courier):
        body = create_courier.login_courier_body
        
        response = CourierMethods.login_courier(body)

        assert response.status_code == 200
        assert "id" in response.json()
    
    @allure.title('Проверка на невозможность авторизации с пустым обязательным полем {key}')
    @allure.description('Проверяется тело и код ответа')
    @pytest.mark.parametrize('key', ['login', 'password'])
    def test_missing_login_or_password_returns_error(self, key, create_courier):
        body = create_courier.login_courier_body
        body[key] = ''

        response = CourierMethods.login_courier(body)

        assert response.status_code == 400
        assert response.json() == EVLoginCourier.expected_body_missing_login_or_password
    
    @allure.title('Проверка на невозможность авторизации с несуществующим логином или паролем')
    @allure.description('Проверяется тело и код ответа')
    @pytest.mark.parametrize('key1, key2', [('login', 'password'), ('password', 'login')])
    def test_no_exist_login_or_password_returns_error(self, create_courier, key1, key2):
        body = create_courier.login_courier_body
        body[key1] = body[key2]

        response = CourierMethods.login_courier(body)

        assert response.status_code == 404
        assert response.json() == EVLoginCourier.expected_body_no_exist_login_or_password

    # Добавлен новый тест после ревью
    @allure.title('Проверка авторизации с несуществующими логином и паролем')
    @allure.description('Проверяется тело и код ответа')
    def test_no_exist_login_and_password_returns_error(self):
        body = {
            "login": "nonexistent_login_12345",
            "password": "nonexistent_password_12345"
        }

        response = CourierMethods.login_courier(body)

        assert response.status_code == 404
        assert response.json() == EVLoginCourier.expected_body_no_exist_login_or_password
