import requests
import json

URL = "https://dummyjson.com/products/1"

try:
    r = requests.get(URL, timeout=10)
    r.raise_for_status()
    data = r.json()  # in Python-Objekt umwandeln
    print(json.dumps(data, indent=2, ensure_ascii=False))
except requests.RequestException as e:
    print("HTTP-Fehler oder Verbindungsproblem:", e)
except ValueError as e:
    print("Antwort war kein gültiges JSON:", e)
