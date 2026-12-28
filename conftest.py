import pytest

from helpers.api_client import ScooterApi
from helpers.generators import generate_courier_data, generate_order_data


@pytest.fixture
def api():
    return ScooterApi()


@pytest.fixture
def created_courier(api):
    payload = generate_courier_data()
    response = api.create_courier(payload)
    assert response.status_code == 201

    login_response = api.login_courier({
        'login': payload['login'],
        'password': payload['password'],
    })
    courier_id = login_response.json()['id']

    yield {'payload': payload, 'id': courier_id}

    api.delete_courier(courier_id)


@pytest.fixture
def created_order(api):
    response = api.create_order(generate_order_data())
    assert response.status_code == 201
    track = response.json()['track']

    track_response = api.get_order_by_track(track)
    assert track_response.status_code == 200

    return track_response.json()['order']['id']
