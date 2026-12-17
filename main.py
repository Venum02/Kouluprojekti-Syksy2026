#Ensiksi haettiin "kysymykset" tiedostosta funktiot nimeltä "hae_helppo", "hae_keskitaso" sekä "hae_vaikea".

from kysymykset import hae_helppo
from kysymykset import hae_keskitaso
from kysymykset import hae_vaikea

#Sitten teimme funktion "def nayta_valikko", jonka tehtävän on näyttää ohjelman päävalikko ja palauttaa käyttäjän valitsema valinta.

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

#Tässä tapahtuu varsinaiset kysymykset. Oikeasta vastauksesta saa 1 pisteen. print(kysymys[0] tulostaa kysysymksen ja print(kysymys[1]) tulostaa vastauksen.

def pelaa(kysymykset):

    pisteet = 0

    for kysymys in kysymykset:

        print()
        print(kysymys[0])

        vastaus = input("Anna vastauksesi: ")

        if vastaus.lower() == kysymys[1].lower():
            print("Oikein!")
            pisteet += 1

        else:
            print("Väärin")
            print("Ei haittaa! Välillä mestaritkin epäonnistuu.")
            print("Oikea vastaus oli:", kysymys[1])

    return pisteet

#Tämä funktio tallentaa nimen ja pisteet "tulokset.txt" tiedostoon.

def tallenna_tulos(nimi, pisteet):
    tiedosto = open("tulokset.txt", "a", encoding="utf-8")
    tiedosto.write(nimi + " - " + str(pisteet) + " pistettä\n")
    tiedosto.close()

#Tämä funktio tuo tulokset.txt tiedostosta tiedot pääohjelmaan.

def nayta_tulokset():

    print()
    

    tiedosto = open("tulokset.txt", "r", encoding="utf-8")

    for rivi in tiedosto:
        print(rivi.strip())

    tiedosto.close()

#Tässä tehty silmukka, jonka avulla ohjelma toimii. Break komento on valinta "3" kohdassa. Muuten ohjelma toimii annettujen käskyjen mukaisesti.

while True:

    valinta = nayta_valikko()

    if valinta == "1":

        nimi = kysy_nimi()

        kysymykset = valitse_taso()

        pisteet = pelaa(kysymykset)

        print()
        print("Peli päättyi!")
        print("Tässä on TULOKSET :D")
        print(nimi, "sait", pisteet, "pistettä.")

        tallenna_tulos(nimi, pisteet)
        nayta_tulokset()

    elif valinta == "2":

        nayta_tulokset()

    elif valinta == "3":

        print("Kiitos pelaamisesta! Annathan meille palautetta, jotta voimme kehittää toimintaamme.")
        break

    else:

        print("Virheellinen valinta.")