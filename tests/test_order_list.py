from helpers.generators import generate_order_data


class TestOrderList:

    def test_get_order_list_by_courier(self, api, created_courier):
        order_payload = generate_order_data()
        create_response = api.create_order(order_payload)
        assert create_response.status_code == 201
        track = create_response.json()['track']

        track_response = api.get_order_by_track(track)
        assert track_response.status_code == 200
        order_id = track_response.json()['order']['id']

        accept_response = api.accept_order(order_id, created_courier['id'])
        assert accept_response.status_code == 200

        orders_response = api.get_orders(created_courier['id'])

        assert orders_response.status_code == 200
        orders_ids = [order['id'] for order in orders_response.json()['orders']]
        assert order_id in orders_ids
