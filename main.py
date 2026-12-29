#FASE 1
import requests

codigos = ["sv10.5w-142","sv06.5-075","svp-189","me06-112","30th-145"]
for codigo in codigos:
    url = f"https://api.tcgdex.net/v2/es/cards/{codigo}"
    respuesta = requests.get(url, timeout=10)  # pregunta a la web
    respuesta.raise_for_status()               # si algo va mal, para y avisa
    ficha = respuesta.json()                   # convierte el JSON en diccionario
    print(ficha["name"])  # el nombre de la carta
    print(ficha["pricing"]["cardmarket"]["low"])  # el precio mínimo de CM
    print(ficha["set"]["name"])

