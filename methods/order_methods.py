import requests
import allure

from url import URL


class OrderMethods:
    @staticmethod
    def create_order(body):
        with allure.step('Создать заказа'):
            return requests.post(url=URL.CREATE_ORDER_ENDPOINT, json=body)
    
    @staticmethod
    def cancel_order(track_order: str):
        payload = {
            "track": track_order
        }
        with allure.step(f"Отмена заказа по track {track_order}"):
            return requests.put(url=URL.CANCEL_ORDER_ENDPOINT, params=payload)
    
    @staticmethod
    def get_list_orders():
        with allure.step('Получить список заказов'):
            return requests.get(url=URL.LIST_ORDER_ENDPOINT)
    
    @staticmethod
    def accept_order(id_order: str, id_courier: str):
        payload = {
            "courierId": id_courier
        }
        with allure.step(f"Принять заказ по id заказа {id_order} и по id курьера {id_courier}"):
            return requests.put(url=f"{URL.ACCEPT_ORDER_ENDPOINT}/{id_order}", params=payload)
    
    @staticmethod
    def get_order_by_track(track_order: str):
        payload = {
            "t": track_order
        }
        with allure.step(f"Получить заказ по трекинговому номеру track {track_order}"):
            return requests.get(url=URL.GET_ORDER_BY_TRACK_ENDPOINT, params=payload)
