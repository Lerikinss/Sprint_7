import allure

from helpers.generators import generate_courier_data, generate_order_data


@allure.step('Создать курьера и авторизоваться')
def create_courier_and_login(api):
    payload = generate_courier_data()
    create_response = api.create_courier(payload)
    assert create_response.status_code == 201

    login_response = api.login_courier({
        'login': payload['login'],
        'password': payload['password'],
    })
    assert login_response.status_code == 200

    return {'payload': payload, 'id': login_response.json()['id']}


@allure.step('Удалить курьера, если он был создан')
def delete_courier_if_exists(api, payload):
    login_response = api.login_courier({
        'login': payload['login'],
        'password': payload['password'],
    })
    if login_response.status_code == 200:
        api.delete_courier(login_response.json()['id'])


@allure.step('Создать заказ и получить его номер и id')
def create_order_and_get_data(api):
    response = api.create_order(generate_order_data())
    assert response.status_code == 201
    track = response.json()['track']

    track_response = api.get_order_by_track(track)
    assert track_response.status_code == 200

    return {'track': track, 'id': track_response.json()['order']['id']}


@allure.step('Принять заказ курьером')
def accept_order_for_courier(api, order_id, courier_id):
    response = api.accept_order(order_id, courier_id)
    assert response.status_code == 200
    return response
