import allure


class TestGetOrderByTrack:

    @allure.title('Получение заказа по номеру')
    def test_get_order_by_track_success(self, api, created_order):
        response = api.get_order_by_track(created_order['track'])

        assert response.status_code == 200
        assert response.json()['order']['track'] == created_order['track']

    @allure.title('Получение заказа без номера')
    def test_get_order_by_track_without_track(self, api):
        response = api.get_order_by_track(None)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title('Получение заказа с несуществующим номером')
    def test_get_order_by_track_nonexistent(self, api):
        response = api.get_order_by_track(999999999)

        assert response.status_code == 404
        assert response.json()['message'] == 'Заказ не найден'
