# Kouluprojekti-Syksy2026

Ohjelmointi projekti

Ohjelmointi tietovisa Veeti Nummila, Lucas Nyman ja Severi Raittila



**Työmäärän jakautuminen**

Veeti ideoi ohjelmaa ja teki sen rakennetta. Lucas Nyman loi vuokaavion ja osallistui rakenteet tekoon. Severi tuli mukaan projektiin vähän myöhemmin ja teki hyvin rakennetta

**Ohjelman nimi**

Mahtavan loistelias Tietovisa

Interaktiivinen, komentorivipohjainen tietovisa Pythonilla.

**Mistä ohjelmassa on kysymys?**

Ohjelma on monipuolinen yleistietovisa, jossa pelaaja voi testata osaamistaan kolmella eri vaikeustasolla (helppo, keskitaso ja vaikea). Pelin tavoitteena on kerätä mahdollisimman monta pistettä ja tallentaa oma tulos tulostaululle.

**Mitä ohjelma tekee?**

* **Päävalikko:** Käyttäjä voi aloittaa uuden pelin, tarkastella aiempia tuloksia tai lopettaa ohjelman.
* **Pelaajan tunnistus ja tason valinta:** Peli kysyy pelaajan nimen ja antaa valita halutun vaikeustason ennen kierroksen alkua.
* **Kysymyskierros ja pisteytys:** Ohjelma esittää valitun tason kysymykset yksi kerrallaan, tarkistaa vastaukset (kirjainkoosta riippumatta), antaa välittömän palautteen ja laskee pisteet.
* **Tulosten tallennus:** Pelin päätyttyä pelaajan nimi ja pistemäärä tallennetaan erilliseen tekstitiedostoon (tulokset.txt), josta ne voidaan lukea ja tulostaa milloin tahansa.

**Toteutus**

Ohjelma on toteutettu Pythonilla hyödyntäen kurssilla opittuja rakenteita:
* **Modulaarisuus:** Ohjelma on jaettu pääohjelmaan main.py ja kysymyspankkiin kysymykset.py, josta kysymykset tuodaan funktioina.
* **Tietorakenteet:** Kysymykset ja vastaukset on tallennettu sisäkkäisiin listoihin vaikeustasoittain.
* **Ohjausrakenteet ja funktiot:** Pelin kulku on pilkottu selkeisiin funktioihin ja päävalikko pyörii while-silmukassa. Ehtolauseilla (if-elif-else) hallitaan valintoja ja vastausten tarkistusta.
* **Tiedostonkäsittely:** Tulosten pysyvä tallennus ja lukeminen on toteutettu Pythonin tiedostonkäsittelykomennoilla (open, write, read).

**Ohjelman käynnistys:**

1. Kopioi koodi Githubista painamalla vihreää "code" nappia sekä "copy" nappia.

2. Avaa VSC. Paina Ctrl + shift + p. Tämä avaa ylä hakukentän.

3. Kirjoita Git: clone ja paina enter. Tämän jälkeen liitä kopioimasi linkki.

4. Tämän jälkeen sovellus pyytää lupaa avata ohjelma työpöydälle ja voit hyväksyä sen.

5. Pelin voit aloittaa painamalla oikeasta yläkulmasta "Run python file". Tällöin Terminaliin avautuu ohjelma ja vastaat siellä kysymyksiin.

**Kuvakaappaukset**

Alapuolella vuokaaviosta tehty mallinnus.

![alt text](image.png) 

Käytimme Gemini ja Chatgpt tekoälyä ohjelman koodirakenteen suunnitteluun, koska meillä ei ollut aiempaa kokemusta semmoisen luonnista. Luonnostelimme itse eri vaiheita ja pyysimme tekoälyltä arviota niiden toiminnasta. Lisäksi ratkaisimme useita ongelmia tekoälyn avulla. 

**Kehityksen aikana koetut haasteet** 

Projektin aikana kohtasimme versionhallintaan liittyvän haasteen: koska pelin tulokset tallentuivat suoraan Git-seurannassa olevaan `tulokset.txt-tiedostoon, jokainen testipeli muutti tiedostoa paikallisesti. Kun teimme muutoksia ja synkronointeja samanaikaisesti, tämä aiheutti toistuvia yhdistämisristiriitoja (Merge Conflict).

Ratkaisimme ongelman luomalla projektiin .gitignore-tiedoston ja poistamalla tulokset.txt-tiedoston Gitin seurannasta promptilla (git rm --cached). Näin pelin tulostiedosto päivittyy edelleen paikallisesti reaaliajassa jokaisen pelikerran jälkeen, mutta ei enää sotke koodin versionhallintaa.

**https://youtu.be/mYnmxgBb7eU** Linkki videoon