# Тестирование API сервиса Яндекс Самокат
1. Основа для написания автотестов — фреймворк Pytest.
2. Библитека для генерации отчёта Allure.
2. Установить зависимости:
— pip3 install -r requirements.txt
— pip install -r requirements.txt (если Python второй версии)

Проведённые тесты:
- Создание курьера test_create_courier
    - test_create_courier_success
    - test_cannot_create_duplicate_courier
    - test_missing_login_or_password_returns_error
    - test_create_courier_with_existing_login_returns_error
- Логин курьера test_login_courier
    - test_login_courier_success
    - test_missing_login_or_password_returns_error
    - test_no_exist_login_or_password_returns_error
    - test_no_exist_login_and_password_returns_error
- Создание заказа test_create_order
    - test_order_creation_with_optional_colors
- Список заказов
    - test_get_list_orders_success
- Удалить курьера
    - test_delete_courier_success
    - test_delete_courier_without_id_returns_error
    - test_delete_courier_non_existent_id_returns_error
- Принять заказ
    - test_accept_order_success
    - test_accept_order_without_id_courier_returns_error
    - test_accept_order_without_id_order_returns_error
    - test_accept_order_with_non_existent_id_courier_returns_error
    - test_accept_order_with_non_existent_id_order_returns_error
- Получить заказ по его номеру
    - test_get_order_by_track_success
    - test_get_order_without_track_returns_error
    - test_get_order_with_non_existent_order_returns_error