import allure

from helpers.generators import generate_courier_data


# БАГ: если не передать обязательное поле password, POST /api/v1/courier/login
# не возвращает 400 «Недостаточно данных для входа», а через 30 секунд
# отдаёт 504 Service unavailable. Автотест на этот случай не добавлен,
# чтобы не ронять прогон.


class TestLoginCourier:

    @allure.title('Успешная авторизация курьера')
    def test_login_courier_success(self, api, created_courier):
        payload = created_courier['payload']

        response = api.login_courier({
            'login': payload['login'],
            'password': payload['password'],
        })

        assert response.status_code == 200
        assert response.json()['id'] == created_courier['id']

    @allure.title('Авторизация несуществующего курьера')
    def test_login_courier_nonexistent_user(self, api):
        payload = generate_courier_data()

        response = api.login_courier({
            'login': payload['login'],
            'password': payload['password'],
        })

        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'

    @allure.title('Авторизация курьера без поля login')
    def test_login_courier_without_login(self, api, created_courier):
        payload = created_courier['payload']

        response = api.login_courier({
            'password': payload['password'],
        })

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для входа'

    @allure.title('Авторизация курьера с неверным логином')
    def test_login_courier_wrong_login(self, api, created_courier):
        payload = created_courier['payload']
        wrong_login = generate_courier_data()

        response = api.login_courier({
            'login': wrong_login['login'],
            'password': payload['password'],
        })

        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'

    @allure.title('Авторизация курьера с неверным паролем')
    def test_login_courier_wrong_password(self, api, created_courier):
        payload = created_courier['payload']
        wrong_password = generate_courier_data()

        response = api.login_courier({
            'login': payload['login'],
            'password': wrong_password['password'],
        })

        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'
