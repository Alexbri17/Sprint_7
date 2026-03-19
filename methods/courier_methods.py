import requests
import allure

from url import URL


class CourierMethods:
    @staticmethod
    def create_courier(body):
        with allure.step('Создать курьера'):
            return requests.post(url=URL.CREATE_COURIER_ENDPOINT, json=body)
    
    @staticmethod
    def login_courier(body):
        with allure.step('Авторизовать курьера'):
            return requests.post(url=URL.LOGIN_COURIER_ENDPOINT, json=body)
    
    @staticmethod
    def delete_courier(id_courier: str):
        with allure.step(f"Удалить курьера с id {id_courier}"):
            return requests.delete(url=f"{URL.DELETE_COURIER_ENDPOINT}/{id_courier}")
