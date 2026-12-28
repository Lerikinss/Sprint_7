from helpers.generators import generate_courier_data


class TestDeleteCourier:

    def test_delete_courier_without_id(self, api):
        response = api.delete_courier('')

        assert response.status_code == 404
        assert response.json()['message'] == 'Not Found.'

    def test_delete_courier_nonexistent_id(self, api):
        response = api.delete_courier(999999999)

        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id нет.'

    def test_delete_courier_success(self, api):
        payload = generate_courier_data()
        create_response = api.create_courier(payload)
        assert create_response.status_code == 201

        login_response = api.login_courier({
            'login': payload['login'],
            'password': payload['password'],
        })
        courier_id = login_response.json()['id']

        response = api.delete_courier(courier_id)

        assert response.status_code == 200
        assert response.json() == {'ok': True}
