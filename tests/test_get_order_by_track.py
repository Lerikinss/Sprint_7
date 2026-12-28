from helpers.generators import generate_order_data


class TestGetOrderByTrack:

    def test_get_order_by_track_success(self, api):
        payload = generate_order_data()
        create_response = api.create_order(payload)
        assert create_response.status_code == 201
        track = create_response.json()['track']

        response = api.get_order_by_track(track)

        assert response.status_code == 200
        assert response.json()['order']['track'] == track

    def test_get_order_by_track_without_track(self, api):
        response = api.get_order_by_track(None)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    def test_get_order_by_track_nonexistent(self, api):
        response = api.get_order_by_track(999999999)

        assert response.status_code == 404
        assert response.json()['message'] == 'Заказ не найден'
