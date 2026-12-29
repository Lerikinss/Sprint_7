import allure


class TestAcceptOrder:

    @allure.title('Успешное принятие заказа курьером')
    def test_accept_order_success(self, api, created_courier, created_order):
        response = api.accept_order(created_order['id'], created_courier['id'])

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    @allure.title('Принятие заказа без id курьера')
    def test_accept_order_without_courier_id(self, api, created_order):
        response = api.accept_order(created_order['id'], None)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title('Принятие заказа с несуществующим id курьера')
    def test_accept_order_wrong_courier_id(self, api, created_order):
        response = api.accept_order(created_order['id'], 999999999)

        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id не существует'

    @allure.title('Принятие заказа без id заказа')
    def test_accept_order_without_order_id(self, api, created_courier):
        response = api.accept_order('', created_courier['id'])

        assert response.status_code == 404
        assert response.json()['message'] == 'Not Found.'

    @allure.title('Принятие заказа с несуществующим id заказа')
    def test_accept_order_wrong_order_id(self, api, created_courier):
        response = api.accept_order(999999999, created_courier['id'])

        assert response.status_code == 404
        assert response.json()['message'] == 'Заказа с таким id не существует'
