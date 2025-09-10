import allure
from faker import Faker

import data

fake = Faker("ru_RU")

from methods.user_methods import UserMethods


class TestUserLogin():

    @allure.title('Авторизация пользователя:')

    @allure.description('Успешная авторизация ранее зарегистрированного пользователя')
    @allure.testcase('Тест-кейс из Sprint_11')
    def test_autorize_user_uniq_email(self, user):
        response = UserMethods().login_user(user[2], user[3])
        print(response)
        assert response[0] == data.CODE_USER_LOGIN_OK

