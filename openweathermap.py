import requests

Apilink="https://pokeapi.co/api/v2/"

def dataWeather():
    Api=requests.get(Apilink) 
    data = Api.json()[""]
    print (data)
dataWeather()