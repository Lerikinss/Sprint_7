class TestAcceptOrder:

    def test_accept_order_success(self, api, created_courier, created_order):
        response = api.accept_order(created_order, created_courier['id'])

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    def test_accept_order_without_courier_id(self, api, created_order):
        response = api.accept_order(created_order, None)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    def test_accept_order_wrong_courier_id(self, api, created_order):
        response = api.accept_order(created_order, 999999999)

        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id не существует'

    def test_accept_order_without_order_id(self, api, created_courier):
        response = api.accept_order('', created_courier['id'])

        assert response.status_code == 404
        assert response.json()['message'] == 'Not Found.'

    def test_accept_order_wrong_order_id(self, api, created_courier):
        response = api.accept_order(999999999, created_courier['id'])

        assert response.status_code == 404
        assert response.json()['message'] == 'Заказа с таким id не существует'
