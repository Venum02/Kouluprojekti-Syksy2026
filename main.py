#Ensiksi haettiin "kysymykset" tiedostosta funktiot nimeltä "hae_helppo", "hae_keskitaso" sekä "hae_vaikea".

from kysymykset import hae_helppo
from kysymykset import hae_keskitaso
from kysymykset import hae_vaikea

# Sitten teimme funktion "def nayta_valikko", jonka tehtävän on näyttää ohjelman päävalikko ja palauttaa käyttäjän valitsema valinta.

def nayta_valikko():

    print()
    print("Mahtavan loistelias Tietovisa")
    print("1 - Aloita peli")
    print("2 - Tulokset")
    print("3 - Lopeta peli")

    return input("Valinta: ")

#Funktio, joka kysyy nimeä

def kysy_nimi():
    nimi = input("Anna kaunis nimesi: ")
    return nimi

#Funktio tulostaa valikon, josta voi valita vaikeustason. Tämän jälkeen ohjelma hakee kyseisen vaikeustason kysymykset "Kysymykset" tiedostosta.

def valitse_taso():

    print()
    print("Valitse vaikeustaso")
    print("1 - Helppo")
    print("2 - Keskitaso")
    print("3 - Vaikea")

    valinta = input("Valinta: ")

    if valinta == "1":
        return hae_helppo()

    elif valinta == "2":
        return hae_keskitaso()

    elif valinta =="3":
        return hae_vaikea()

    else:
        print("Nyt meni kyllä aivan mönkään. Siirräämme sinut helppoon vaikeustasoon")
        return hae_helppo()

    
