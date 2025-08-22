import requests

def get_crypto_prices():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin,ethereum,dogecoin",  # coins you want
        "vs_currencies": "usd"              # currency (usd, eur, pkr etc.)
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()
        return data
    except Exception as e:
        print("Error fetching crypto data:", e)
        return None

if __name__ == "__main__":
    prices = get_crypto_prices()
    if prices:
        print("=== Crypto Prices ===")
        print(f"Bitcoin (BTC): ${prices['bitcoin']['usd']}")
        print(f"Ethereum (ETH): ${prices['ethereum']['usd']}")
        print(f"Dogecoin (DOGE): ${prices['dogecoin']['usd']}")
