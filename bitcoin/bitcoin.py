import sys
import requests
import json



if len(sys.argv) != 2:
            sys.exit("Missing command-line argument")
try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=d2b7688bd258b982d0423a73cb3e3491810b2857162907f0bf0b93d14833159f")

    data = response.json()
    price = float(data["data"]["priceUsd"])
    result = price * n
    print(f"${result:,.4f}")
except requests.RequestException:
       sys.exit("Request failed")
