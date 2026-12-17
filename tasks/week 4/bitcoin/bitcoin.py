import requests
import sys

if len(sys.argv) == 1:
    sys.exit("Missing command-line argument")

try:
    n = float(sys.argv[1])
    bitcoin = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=01e3986c2d2c969573a3f1edc8ae80b13fdf04e3897fcb6d86a41b9b89dded77")
    text = bitcoin.json()
    price = float(text["data"]["priceUsd"])
    price = round(price, 4) * n
    print(f"${price:,}")

except requests.RequestException:
    sys.exit()
except ValueError:
    sys.exit("Command-line argument is not a number")

