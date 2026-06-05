import random
import string
from faker import Faker

fake = Faker(locale="ru_RU")


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))


def generate_new_user_data():
    """Генерирует случайные данные для нового пользователя."""
    return {
        "email": fake.email(),
        "password": generate_random_string(8),
        "name": fake.first_name()
    }