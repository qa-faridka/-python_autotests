import requests

URL = 'https://api.pokemonbattle.ru/v2'
Token = 'f4b6a65a906f02538d6766677e7b70e3'
Header = {'Content-Type' : 'application/json', 'trainer_token': Token}
body_create = {
    "name": "Yyyy",
    "photo_id": 444
}
Body_update = {
    "pokemon_id": "535795",
    "name": "Кальян"
}
Body_add =  {
    "pokemon_id": "535793"
}
# responce_create = requests.post(url = f'{URL}/pokemons', headers=Header, json = body_create)
# print(responce_create.text)

# pokemon_id = responce_create.json()['id']
# print (pokemon_id)

# responce_update = requests.patch(url= f'{URL}/pokemons', headers=Header, json = Body_update)
# print(responce_update.text)

responce_add = requests.post(url= f'{URL}/trainers/add_pokeball', headers=Header, json = Body_add)
print (responce_add.text)

