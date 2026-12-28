Sprint 7: автотесты API сервиса Яндекс.Самокат — https://qa-scooter.praktikum-services.ru/docs/

Что проверяем:
- создание курьера;
- логин курьера;
- создание заказа (с параметризацией по цвету);
- список заказов;
- дополнительно: удаление курьера, принятие заказа, получение заказа по номеру.

Структура проекта: helpers/, tests/, conftest.py, allure_results/.

Найденные дефекты:
- POST /api/v1/courier без обязательного поля firstName (по документации — обязательное) возвращает 201 {"ok": true} и создаёт курьера вместо ожидаемой ошибки 400 «Недостаточно данных для создания учетной записи». Задокументировано комментарием в tests/test_create_courier.py.
- POST /api/v1/courier/login без обязательного поля password не возвращает 400 «Недостаточно данных для входа», а через 30 секунд отдаёт 504 Service unavailable. Задокументировано комментарием в tests/test_login_courier.py.

Запуск:
pip install -r requirements.txt
python3 -m pytest tests --alluredir=allure_results
allure serve allure_results

