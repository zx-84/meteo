import json
import urllib.request
from pathlib import Path

url = "https://api.open-meteo.com/v1/forecast?latitude=-21.000238&longitude=55.684327&current=temperature_2m,precipitation,wind_speed_10m,relative_humidity_2m&timezone=Indian%2FReunion"

reponse = urllib.request.urlopen(url)
texte = reponse.read().decode("utf-8")
donnees = json.loads(texte)

dossier = Path("docs")
dossier.mkdir(exist_ok=True)

fichier = dossier / "meteo.json"
fichier.write_text(
    json.dumps(donnees, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
