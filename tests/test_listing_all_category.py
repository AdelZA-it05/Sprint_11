import json
import allure
import requests

from faker import Faker
fake = Faker("ru_RU")

import data
from methods.user_methods import UserMethods
from methods.listing_methods import ListingMethods


class TestListing():

    @allure.title('Создание объявления:')

    @allure.description('Успешное создание объявления в любой категории')
    @allure.testcase('Тест-кейс из Sprint_11')
    def test_create_listing(self, authorize_user):
        response = ListingMethods().create_listing(list_name=fake.text(15), category="Авто", condition="Новый",
                                                   city="Москва", discription=fake.text(25), price=fake.pyint(1, 100),
                                                   param_token=authorize_user[3])
        assert response[0] == data.CODE_USER_LOGIN_OK


    @allure.title('Редактирование объявления:')

    @allure.description('Успешное редактирование любого поля объявления')
    @allure.testcase('Тест-кейс из Sprint_11')
    def test_update_listing(self, listing):
        response = ListingMethods().update_listing(list_name=fake.text(15), category="Авто", condition="Новый",
                                                   city="Москва", discription=fake.text(25), price=fake.pyint(1, 100),
                                                   param_token=listing[3], id_listing=listing[2])
                                                   # param_token=authorize_user[3], id_listing=listing[2])
        resp_get = ListingMethods().get_offer_listing(listing[3], 1)
        assert response[0] == data.CODE_LISTING_UPDATE_OK and resp_get[0] == data.CODE_LISTING_UPDATE_OK and response[2] == resp_get[2]

    @allure.description('Редактирование объявления, созданного не тем пользователем, под токеном которого производится редактирование')
    @allure.testcase('Тест-кейс из Sprint_11')
    def test_update_another_listing(self, listing):
        user_reg = UserMethods().registration_user()
        user_autorize = UserMethods().login_user(user_reg[2], user_reg[3])

        response = ListingMethods().update_listing(list_name=fake.text(15), category="Авто", condition="Новый",
                                                   city="Москва", discription=fake.text(25), price=fake.pyint(1, 100),
                                                   param_token = user_autorize[3], id_listing = listing[2])

        assert response[0] == data.CODE_LISTING_UPDATE_ERR and response[1][12:68] == data.MSG_LISTING_UPDATE_ERR


    @allure.title('Удаление объявления:')

    @allure.description('Успешное удаление объявления')
    @allure.testcase('Тест-кейс из Sprint_11')
    def test_delete_listing(self, authorize_user, listing):
        response = ListingMethods().dalete_listing(param_token=authorize_user[3], id_listing=listing[2])
        assert response[0] == data.CODE_LISTING_UPDATE_OK and response[1]['message'] == data.MSG_DEL_LIST
