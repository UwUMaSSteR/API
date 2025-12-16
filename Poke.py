import requests

Apilink="https://pokeapi.co/api/v2/"

def dataPokemon():
    Api=requests.get(Apilink) 
    dataheight = Api.json()["height"]
    dataweight = Api.json()["weight"]
    print (dataheight,dataweight)
dataPokemon()