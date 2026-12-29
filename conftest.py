import pytest

from helpers.api_client import ScooterApi
from helpers.api_helpers import (
    accept_order_for_courier,
    create_courier_and_login,
    create_order_and_get_data,
    delete_courier_if_exists,
)
from helpers.generators import generate_courier_data


@pytest.fixture
def api():
    return ScooterApi()


@pytest.fixture
def new_courier(api):
    payload = generate_courier_data()
    yield payload
    delete_courier_if_exists(api, payload)


@pytest.fixture
def created_courier(api):
    courier = create_courier_and_login(api)
    yield courier
    api.delete_courier(courier['id'])


@pytest.fixture
def created_order(api):
    return create_order_and_get_data(api)


@pytest.fixture
def accepted_order(api, created_courier, created_order):
    accept_order_for_courier(api, created_order['id'], created_courier['id'])
    return created_order
