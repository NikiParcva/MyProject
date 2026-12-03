import os
from dotenv import load_dotenv
import requests

load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_exchange_rates():
    url = "https://api.apilayer.net/exchangerate/v1/latest"
    params = {
        "access_key": API_KEY
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()["rates"]


def convert_to_rub(transaction: dict) -> float:
    amount = float(transaction["operationAmount"]["amount"])
    currency = transaction["operationAmount"]["currency"]["code"]


    if currency == "RUB":
        return amount

    if currency not in ("USD", "EUR"):
        raise ValueError(f"Неизвестная валюта: {currency}")

    rates = get_exchange_rates()
    rates_USD = rates["USD"]
    rates_RUB = rates["RUB"]

    if currency == "USD":
      result = amount * rates_RUB / rates_USD
      return result

    elif currency == "EUR":
      result = amount * rates_RUB
      return result

    else:
        raise ValueError(f"Неизвестная валюта: {currency}")

