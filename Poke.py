import requests

Apilink="https://pokeapi.co/api/v2/pokemon/Pikachu"

def dataPokemon():
    Api=requests.get(Apilink) 
    Tekst= Api.json()
    dataheight = Tekst ["height"]
    dataweight = Tekst ["weight"]
    print ("Height:",dataheight,"Weight:",dataweight)
