from Poke import dataPokemon
from Cat import dataCat
from openweathermap import dataWeather


while True:
    valg_av_bruker=input ("Hva hil du velge å hente data om: cat/pokemon/wether?").lower

    if valg_av_bruker == "cat":
        dataCat()
        break
    elif valg_av_bruker == "pokemon":
        dataPokemon()
        break
    elif valg_av_bruker == "wether":
        dataWeather()
        break
    else:
        print ("Det vet jeg ikke om")

    





