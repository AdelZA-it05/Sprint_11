import requests
from faker import Faker
fake = Faker("ru_RU")
import json
import allure

import data

class ListingMethods():
    @allure.step('создание объявления')
    def create_listing(self, list_name, category, condition, city, discription, price, param_token):
        fields = {
            ('name', (None, list_name)),
            ('category', (None, category)),
            ('condition', (None, condition)),
            ('city', (None, city)),
            ('description', (None, discription)),
            ('price', (None, str(price)))
        }

        headers = {
            'Authorization': f'Bearer {param_token}'
        }
        response = requests.post(f'{data.BASE_URL}{data.LISTING_URL}', files=fields, headers=headers)
        try:
            return response.status_code, response.json(), response.json()["id"], param_token
        except Exception:
            return response.status_code , response.text, '', ''

    @allure.step('редактирование объявления')
    def update_listing(self, list_name, category, condition, city, discription, price, param_token, id_listing):

        fields = {
            ('name', (None, list_name)),
            ('category', (None, category)),
            ('condition', (None, condition)),
            ('city', (None, city)),
            ('description', (None, discription)),
            ('price', (None, str(price)))
        }

        headers = {
            'Authorization': f'Bearer {param_token}'
        }
        response = requests.patch(f'{data.BASE_URL}{data.UPDATE_LISTING_URL}/{id_listing}', files=fields, headers=headers)
        try:
            return response.status_code, response.json(), response.json()["id"]
        except Exception:
            return response.status_code , response.text, ''

    @allure.step('получение объявления')
    def get_offer_listing(self, token, par_id):
        header = {'Authorization': f'Bearer {token}'}
        response = requests.get(f'{data.BASE_URL}{data.GET_OFFER_LISTING}{par_id}', headers=header)
        try:
            return response.status_code, response.json(), response.json()['offers'][-1]['id']
        except Exception:
            return response.status_code, response.text, ''

    @allure.step('удаление объявления')
    def dalete_listing(self, param_token, id_listing):

        headers = {
            'Authorization': f'Bearer {param_token}'
        }

        response = requests.delete(f'{data.BASE_URL}{data.DELETE_LISTING_URL}/{id_listing}', headers=headers)
        try:
            return response.status_code, response.json()
        except Exception:
            return response.status_code , response.text
