import requests


class ScooterApi:
    base_url = 'https://qa-scooter.praktikum-services.ru/api/v1'

    def create_courier(self, payload):
        return requests.post(f'{self.base_url}/courier', json=payload)

    def login_courier(self, payload):
        return requests.post(f'{self.base_url}/courier/login', json=payload)

    def delete_courier(self, courier_id):
        return requests.delete(f'{self.base_url}/courier/{courier_id}')

    def create_order(self, payload):
        return requests.post(f'{self.base_url}/orders', json=payload)

    def get_order_by_track(self, track):
        return requests.get(f'{self.base_url}/orders/track', params={'t': track})

    def accept_order(self, order_id, courier_id):
        return requests.put(
            f'{self.base_url}/orders/accept/{order_id}',
            params={'courierId': courier_id},
        )

    def get_orders(self, courier_id):
        return requests.get(f'{self.base_url}/orders', params={'courierId': courier_id})
