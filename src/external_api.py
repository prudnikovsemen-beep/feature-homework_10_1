# src/external_api.py
import requests
from typing import Dict, Any, Optional

API_URL = "https://api.apilayer.com/exchangerates_data/live"

def get_exchange_rate(currency_code: str) -> float:
    """
    Получает курс валюты.
    ВАЖНО: согласно требованиям задания, курс должен быть в поле 'result'.
    """
    try:
        response = requests.get(
            API_URL,
            params={"base": "USD", "symbols": currency_code.upper()},
            timeout=5,
        )
        response.raise_for_status()
        data: Dict[str, Any] = response.json()

        # ГЛАВНОЕ ТРЕБОВАНИЕ: берём строго по ключу "result"
        rate = data.get("result")

        if rate is None:
            return 0.0

        return float(rate)
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return 0.0


def convert_transaction_to_rub(transaction: Dict[str, Any]) -> float:
    amount = transaction.get("amount", 0)
    currency = transaction.get("currency", "RUB")

    if currency == "RUB":
        return float(amount)

    rate = get_exchange_rate(currency)
    if rate == 0.0:
        return 0.0

    return float(amount) * rate
