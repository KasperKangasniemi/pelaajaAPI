# PelaajaAPI

REST API pelaajien ja eventtien hallintaan.

## Käytetyt teknologiat

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite

## Projektin rakenne

```text
FASTAPI/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
├── README.md
├── requirements.txt
├── players.db
Asennus

Siirry projektikansioon:

cd FASTAPI

Luo virtuaaliympäristö:

py -3.13 -m venv venv

Aktivoi virtuaaliympäristö Windows PowerShellissä:

.\venv\Scripts\Activate.ps1

Asenna riippuvuudet:

pip install -r requirements.txt
Käynnistys

Käynnistä palvelin:

uvicorn app.main:app --reload
Swagger dokumentaatio

Avaa selaimessa:

http://127.0.0.1:8000/docs
Endpointit
Pelaajat
GET /players
POST /players
GET /players/{player_id}
GET /players/{player_id}/events
POST /players/{player_id}/events
Eventit
GET /events
Sallitut eventtityypit
level_started
level_solved
Tietokanta

SQLite-tietokanta tallennetaan tiedostoon:

players.db

Tekoälyn käyttö

Käytin tekoälyä apuna projektin rakenteen suunnittelussa, FastAPI-endpointtien toteutuksessa, SQLite-tietokannan määrittelyssä sekä virhetilanteiden tarkistamisessa.

Varmistin ratkaisun oikeellisuuden testaamalla endpointit Swagger-käyttöliittymässä ja vertaamalla toimintaa tehtävänannon vaatimuksiin.