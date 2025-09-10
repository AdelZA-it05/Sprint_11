import allure
from faker import Faker

import data

fake = Faker("ru_RU")

from methods.user_methods import UserMethods


class TestUserReg():

    @allure.title('Регистрация пользователя:')

    @allure.description('Успешная регистрация нового пользователя с уникальным email (генерировать новый email для каждого теста регистрации обязательно)')
    @allure.testcase('Тест-кейс из Sprint_11')
    def test_reg_user_uniq_email(self):
        response = UserMethods().registration_user()
        assert response[0] == data.CODE_USER_REG_OK

    @allure.description('Повторная регистрация пользователя (используется email который уже есть в БД)')
    @allure.testcase('Тест-кейс из Sprint_11')
    def test_reg_user_double_email(self, user):
        response = UserMethods().registration_user(email=user[2])
        assert response[0] == data.CODE_USER_REG_ERR
