# pip install requests

import requests

URL = "https://www.google.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; demo-script/1.0)"
}

try:
    r = requests.get(URL, headers=HEADERS, timeout=10)
    r.raise_for_status()  # Fehler werfen bei HTTP != 200
    print(r.text)         # HTML in stdout
except requests.RequestException as e:
    print("HTTP-Fehler oder Verbindungsproblem:", e)
