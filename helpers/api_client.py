import allure
import requests

from helpers.constants import (
    BASE_URL,
    COURIER,
    COURIER_LOGIN,
    ORDERS,
    ORDERS_ACCEPT,
    ORDERS_TRACK,
)


class ScooterApi:
    base_url = BASE_URL

    @allure.step('Создать курьера')
    def create_courier(self, payload):
        return requests.post(f'{self.base_url}{COURIER}', json=payload)

    @allure.step('Авторизовать курьера')
    def login_courier(self, payload):
        return requests.post(f'{self.base_url}{COURIER_LOGIN}', json=payload)

    @allure.step('Удалить курьера')
    def delete_courier(self, courier_id):
        return requests.delete(f'{self.base_url}{COURIER}/{courier_id}')

    @allure.step('Создать заказ')
    def create_order(self, payload):
        return requests.post(f'{self.base_url}{ORDERS}', json=payload)

    @allure.step('Получить заказ по номеру')
    def get_order_by_track(self, track):
        return requests.get(f'{self.base_url}{ORDERS_TRACK}', params={'t': track})

    @allure.step('Принять заказ')
    def accept_order(self, order_id, courier_id):
        return requests.put(
            f'{self.base_url}{ORDERS_ACCEPT}/{order_id}',
            params={'courierId': courier_id},
        )

    @allure.step('Получить список заказов курьера')
    def get_orders(self, courier_id):
        return requests.get(f'{self.base_url}{ORDERS}', params={'courierId': courier_id})
