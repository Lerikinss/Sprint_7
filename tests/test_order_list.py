import allure


class TestOrderList:

    @allure.title('Получение списка заказов курьера')
    def test_get_order_list_by_courier(self, api, created_courier, accepted_order):
        response = api.get_orders(created_courier['id'])

        assert response.status_code == 200
        orders_ids = [order['id'] for order in response.json()['orders']]
        assert accepted_order['id'] in orders_ids
