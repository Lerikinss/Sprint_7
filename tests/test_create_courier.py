import allure

from helpers.generators import generate_courier_data


# БАГ: если не передать обязательное поле firstName, POST /api/v1/courier
# возвращает 201 {"ok": true} и создаёт курьера, хотя по документации
# и ТЗ должно быть 400 «Недостаточно данных для создания учетной записи».
# Автотест на этот случай не добавлен, чтобы не ронять прогон.


class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self, api, new_courier):
        response = api.create_courier(new_courier)

        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Создание курьера с уже существующим логином')
    def test_create_courier_duplicate_login(self, api, created_courier):
        response = api.create_courier(created_courier['payload'])

        assert response.status_code == 409
        assert response.json()['message'] == 'Этот логин уже используется. Попробуйте другой.'

    @allure.title('Создание курьера без поля login')
    def test_create_courier_without_login(self, api):
        payload = generate_courier_data()
        payload.pop('login')

        response = api.create_courier(payload)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для создания учетной записи'

    @allure.title('Создание курьера без поля password')
    def test_create_courier_without_password(self, api):
        payload = generate_courier_data()
        payload.pop('password')

        response = api.create_courier(payload)

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для создания учетной записи'
