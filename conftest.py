import pytest
from faker import Faker
fake = Faker("ru_RU")

from methods.user_methods import UserMethods
from methods.listing_methods import ListingMethods


@pytest.fixture()
def user():
    response = UserMethods().registration_user()
    return response

@pytest.fixture()
def authorize_user(user):
    response = UserMethods().login_user(user[2], user[3])
    return response

@pytest.fixture()
def listing(authorize_user):
    response = ListingMethods().create_listing(list_name=fake.text(15), category="Авто", condition="Новый",
                                               city="Москва", discription=fake.text(25), price=fake.pyint(1, 100),
                                               param_token=authorize_user[3])
    return response