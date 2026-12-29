import allure


class TestDeleteCourier:

    @allure.title('Удаление курьера без id')
    def test_delete_courier_without_id(self, api):
        response = api.delete_courier('')

        assert response.status_code == 404
        assert response.json()['message'] == 'Not Found.'

    @allure.title('Удаление курьера с несуществующим id')
    def test_delete_courier_nonexistent_id(self, api):
        response = api.delete_courier(999999999)

        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id нет.'

    @allure.title('Успешное удаление курьера')
    def test_delete_courier_success(self, api, created_courier):
        response = api.delete_courier(created_courier['id'])

        assert response.status_code == 200
        assert response.json() == {'ok': True}
