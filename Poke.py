import requests

Apilink="https://pokeapi.co/api/v2/"

def dataPokemon():
    Api=requests.get(Apilink) 
    Tekst= Api.json()
    height = Tekst["height"]
    weight = Tekst["weight"]
    print (f"dataheight,dataweight)
dataPokemon()