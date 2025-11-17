import requests
import pytest
URL = 'https://api.pokemonbattle.ru/v2'
Token = 'f4b6a65a906f02538d6766677e7b70e3'
Header = {'Content-Type' : 'application/json', 'trainer_token': Token}
Trainer_id = '42645'

def test_status_code():
    responce=requests.get(url=f'{URL}/trainers', params = {'trainer_id' :Trainer_id})
    assert responce.status_code == 200