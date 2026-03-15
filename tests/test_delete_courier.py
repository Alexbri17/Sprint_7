import allure

from methods.courier_methods import CourierMethods
from data import ExpectedValueForDeleteCourier as EVDeleteCourier


class TestDeleteCourier:
    @allure.title('Проверка успешного удаления курьера')
    @allure.description('Проверяется тело и код ответа')
    def test_delete_courier_success(self, id_courier):
        response = CourierMethods.delete_courier(id_courier=id_courier)

        assert response.status_code == 200
        assert response.json() == EVDeleteCourier.expected_body_successfully_delete_courier
    
    @allure.title('Проверка возврата ошибки если отправить запрос без id')
    @allure.description('Проверяется тело и код ответа')
    def test_delete_courier_without_id_returns_error(self):
        response = CourierMethods.delete_courier(id_courier='')

        assert response.status_code == 400
        assert response.json() == EVDeleteCourier.expected_body_delete_courier_without_id

    @allure.title('Проверка возврата ошибки если отправить запрос с несуществующим id')
    @allure.description('Проверяется тело и код ответа')
    def test_delete_courier_non_existent_id_returns_error(self):
        response = CourierMethods.delete_courier(id_courier='0000')

        assert response.status_code == 404
        assert response.json() == EVDeleteCourier.expected_body_delete_courier_non_existent_id
