import requests

Apilink="https://api.openweathermap.org/data/2.5/weather?lat=59.95&lon=10.44&appid=0f92a02e445b4e840a016af1d53e697f"

def dataWeather():
    Api=requests.get(Apilink)
    if Api.status_code != 200:
        print(Api.status_code)
        return "Error"

    Tekst = Api.json()
    datamain = Tekst ["main"] ["temp"]
    print("Akurat nå det er:",datamain,"grader i Fahrenheit")
