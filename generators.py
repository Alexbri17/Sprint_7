import random
import string

from faker import Faker


fake_ru = Faker('ru_RU')

def generate_courier_body():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
    
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }

def generate_order_body():
    return {
        "firstName": fake_ru.first_name(),
        "lastName": fake_ru.last_name(),
        "address": fake_ru.street_address(),
        "metroStation": fake_ru.random_int(min=1, max=225),
        "phone": fake_ru.phone_number(),
        "rentTime": fake_ru.random_int(min=1, max=7),
        "deliveryDate": fake_ru.date_between(start_date='today', end_date='+5d').strftime('%Y-%m-%d'),
        "comment": fake_ru.text(max_nb_chars=80),
        "color": fake_ru.random_element([['BLACK'], ['GREY'], []])
    }
