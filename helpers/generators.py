import random
import string
from datetime import date, timedelta


def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))


def generate_courier_data():
    return {
        'login': generate_random_string(10),
        'password': generate_random_string(10),
        'firstName': generate_random_string(10),
    }


def generate_order_data(color=None):
    order_data = {
        'firstName': 'Валерия',
        'lastName': 'Гущина',
        'address': 'Московская область, Егорьевск',
        'metroStation': 67,
        'phone': '+7 999 123 45 67',
        'rentTime': 1,
        'deliveryDate': (date.today() + timedelta(days=1)).isoformat(),
        'comment': 'Тестовый заказ',
    }
    if color is not None:
        order_data['color'] = color
    return order_data
