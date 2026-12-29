import allure
import pytest

from helpers.generators import generate_order_data


class TestCreateOrder:

    @allure.title('Создание заказа с разными вариантами цвета')
    @pytest.mark.parametrize('color', [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY'],
        None,
    ], ids=['BLACK', 'GREY', 'BLACK и GREY', 'без цвета'])
    def test_create_order_with_color(self, api, color):
        payload = generate_order_data(color=color)

        response = api.create_order(payload)

        assert response.status_code == 201
        assert 'track' in response.json()
