class DataForCourier:
    login = None
    password = None
    first_name = None

    def __init__(self, login, password, first_name=first_name):
        self.login = login
        self.password = password
        self.first_name = first_name

    @property
    def create_courier_body(self):
        return {
            "login": self.login,
            "password": self.password,
            "firstName": self.first_name
        }

    @property
    def login_courier_body(self):
        return {
            "login": self.login,
            "password": self.password
        }

class DataForOrder:
    first_name = None
    last_name = None
    address = None
    metro_station = None
    phone = None
    rent_time = None
    delivery_date = None
    comment = None
    color = None

    def __init__(self, first_name, last_name, address, metro_station, phone, rent_time, delivery_date, comment, color):
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.metro_station = metro_station
        self.phone = phone
        self.rent_time = rent_time
        self.delivery_date = delivery_date
        self.comment = comment
        self.color = color
        self.track_order= None
    
    @property
    def create_order_body(self):
        return {
            "firstName": self.first_name,
            "lastName": self.last_name,
            "address": self.address,
            "metroStation": self.metro_station,
            "phone": self.phone,
            "rentTime": self.rent_time,
            "deliveryDate": self.delivery_date,
            "comment": self.comment,
            "color": self.color
        }

    def add_track_order(self, track_order):
        self.track_order = track_order

class ExpectedValueForCreateCourier:
    expected_body_successfully_created_courier = {"ok": True}
    expected_body_duplicate_login = {
        "code": 409,
        "message": "Этот логин уже используется. Попробуйте другой."
    }
    expected_body_missing_login_or_password = {
        "code": 400,
        "message": "Недостаточно данных для создания учетной записи"
    }

class ExpectedValueForLoginCourier:
    expected_body_missing_login_or_password = {
        "code": 400,
        "message": "Недостаточно данных для входа"
    }
    expected_body_no_exist_login_or_password = {
        "code": 404,
        "message": "Учетная запись не найдена"
    }

class ExpectedValueForDeleteCourier:
    expected_body_successfully_delete_courier = {"ok": True}
    expected_body_delete_courier_without_id = {
        "code": 404,
        "message": "Not Found."
    }
    expected_body_delete_courier_non_existent_id = {
        "code": 404,
        "message": "Курьера с таким id нет."
    }

class ExpectedValueForCancelOrder:
    expected_body_successfully_cancel_order = {"ok": True}

class ExpectedValueForAcceptOrder:
    expected_body_successfully_accept_order = {"ok": True}
    expected_body_accept_order_without_id_courier_or_id_order = {
        "code": 400,
        "message": "Недостаточно данных для поиска"
    }
    expected_body_accept_order_without_id_order = {
        "code": 404,
        "message": "Not Found."
    }
    expected_body_accept_order_with_non_existent_id_courier = {
        "code": 404,
        "message": "Курьера с таким id не существует"
    }
    expected_body_accept_order_with_non_existent_id_order = {
        "code": 404,
        "message": "Заказа с таким id не существует"
    }

class ExpectedValueForGetOrderByTrack:
    expected_body_get_order_without_track = {
        "code": 400,
        "message": "Недостаточно данных для поиска"
    }
    expected_body_get_order_with_non_existent_order = {
        "code": 404,
        "message": "Заказ не найден"
    }
