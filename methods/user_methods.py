import requests
from faker import Faker
fake = Faker("ru_RU")
import json
import allure

import data

class UserMethods():
    @allure.step('регистрдция пользователя')
    def registration_user(self, email=None, password=None):
        if not email: email=fake.email()
        if not password: password=fake.password()

        response = requests.post(f'{data.BASE_URL}{data.REGISTR_URL}', data={
            "email": email,
            "password": password,
            "submitPassword": password})
        try:
            return response.status_code, response.json(), email, password, self.get_user_access_token(response.json())
        except Exception:
            return response.status_code , response.text, email, password, ''

    @allure.step('получение email')
    def get_user_email(self, resp_user):
        return resp_user['user']['email']

    @allure.step('получение email')
    def get_user_password(self, resp_user):
        return resp_user['user']['password']

    @allure.step('получение access_token user')
    def get_user_access_token(self, resp_user):
        return resp_user['access_token']['access_token']

    @allure.step('получение access_token autorize_user')
    def get_autorize_user_access_token(self, resp_user):
        return resp_user['token']['access_token']

    @allure.step('авторизация пользователя')
    def login_user(self, email, password):
        data_param = {'email': email, 'password': password}
        response = requests.post(f'{data.BASE_URL}{data.AUTORIZE_URL}', data = data_param)
        try:
            return response.status_code, response.json(), email, self.get_autorize_user_access_token(response.json())
        except Exception:
            return response.status_code , response.text, email, ''
