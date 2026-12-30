import os
import re
import requests

# Hämta API-nyckeln
api_key = os.getenv("VT_API_KEY")

# Ta emot hashvärdet
file_hash = input("Ange SHA-256: ").strip()

# Kontrollera hashvärdet
if not re.fullmatch(r"[a-fA-F0-9]{64}", file_hash):
    print("Ogiltigt SHA-256-värde.")

elif not api_key:
    print("API-nyckeln saknas.")

else:
    # Förbered API-anropet
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    headers = {"x-apikey": api_key}

    try:
        # Skicka förfrågan
        response = requests.get(url, headers=headers, timeout=15)

        # Hantera svaret
        if response.status_code == 200:
            data = response.json()
            stats = data["data"]["attributes"]["last_analysis_stats"]

            print("\nResultat från VirusTotal")
            print("Skadlig:", stats["malicious"])
            print("Misstänkt:", stats["suspicious"])
            print("Ofarlig:", stats["harmless"])
            print("Ingen detektion:", stats["undetected"])

        elif response.status_code == 404:
            print("Hashvärdet är okänt.")

        elif response.status_code == 401:
            print("Ogiltig API-nyckel.")

        elif response.status_code == 429:
            print("Anropsgränsen är uppnådd.")

        else:
            print("HTTP-fel:", response.status_code)

    except requests.RequestException:
        print("Kunde inte hämta rapporten från VirusTotal.")