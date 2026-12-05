import json
import requests

URL_UZIVATEL = "https://jsonplaceholder.typicode.com/users/{}"


def stahni_json(url):
    response = requests.get(url)
    if response.status_code != 200:
        raise ValueError(f"Server vrátil status kód {response.status_code}")
    return response.json()


def zpracuj_uzivatele(id_uzivatele):
    url = URL_UZIVATEL.format(id_uzivatele)
    data = stahni_json(url)

    vysledek = {
        "jmeno": data["name"],
        "email": data["email"],
        "telefon": data["phone"],
        "spolecnost": data["company"]["name"],
    }

    return vysledek


def uloz_do_souboru(data, nazev_souboru):
    with open(nazev_souboru, "w", encoding="utf-8") as file:
        json.dump(data, file)


if __name__ == "__main__":
    # ---------- test funkce stahni_json() ----------
    uzivatel = stahni_json(URL_UZIVATEL.format(1))
    assert isinstance(uzivatel, dict), "stahni_json ma vracet slovnik nebo seznam"
    print(uzivatel["name"])
    assert uzivatel["name"] == "Leanne Graham", "Spatne stazena data uzivatele"

    chyba = False
    try:
        stahni_json(URL_UZIVATEL.format(999))
    except ValueError:
        chyba = True
    assert chyba, "Pro status kod 404 ma stahni_json vyhodit ValueError"

    print("Funkce stahni_json() pracuje spravne")

    # ---------- test funkce zpracuj_uzivatele() ----------
    ocekavane = {
        1: {
            "jmeno": "Leanne Graham",
            "email": "Sincere@april.biz",
            "telefon": "1-770-736-8031 x56442",
            "spolecnost": "Romaguera-Crona",
        },
        2: {
            "jmeno": "Ervin Howell",
            "email": "Shanna@melissa.tv",
            "telefon": "010-692-6593 x09125",
            "spolecnost": "Deckow-Crist",
        },
    }
    for id_uzivatele, ocekavany_vysledek in ocekavane.items():
        vysledek = zpracuj_uzivatele(id_uzivatele)
        print(vysledek)
        assert vysledek == ocekavany_vysledek, f"Spatne zpracovany uzivatel {id_uzivatele}"

    chyba = False
    try:
        zpracuj_uzivatele(999)
    except ValueError:
        chyba = True
    assert chyba, "Pro neexistujiciho uzivatele ma zpracuj_uzivatele vyhodit ValueError"

    print("Funkce zpracuj_uzivatele() pracuje spravne")

    # ---------- test funkce uloz_do_souboru() ----------
    uloz_do_souboru(ocekavane[1], "uzivatel_1.json")
    with open("uzivatel_1.json", "r", encoding="utf-8") as f:
        nactena_data = json.load(f)
    print(nactena_data)
    assert nactena_data == ocekavane[1], "Spatne ulozena data v souboru"

    print("Funkce uloz_do_souboru() pracuje spravne")

    print("VSE V PORADKU")
