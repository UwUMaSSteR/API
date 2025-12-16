import requests

Apilink="https://catfact.ninja/fact"

def dataCat():
    Api=requests.get(Apilink) 
    data = Api.json()["fact"] 
    print (data)
dataCat()