import os
from typing import Dict, Any, Optional

import requests

API_URL = "https://api.apilayer.com/exchangerates_data/latest"

def get_exchange_rate(base_currency: str, target_currency: str = "RUB") -> Optional[float]:
    api_key = os.getenv("EXCHANGE_RATES_API_KEY")
    if not api_key:
        return None

    params = {
        "apikey": api_key,
        "base": base_currency,
        "symbols": target_currency,
    }
    try:
        resp = requests.get(API_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        rates = data.get("rates", {})
        return rates.get(target_currency)
    except Exception:
        return None


def convert_transaction_to_rub(transaction: Dict[str, Any]) -> float:
    amount = transaction.get("amount", 0)
    currency = transaction.get("currency", "RUB").upper()

    if currency == "RUB":
        return float(amount)

    if currency in ("USD", "EUR"):
        rate = get_exchange_rate(currency, "RUB")
        if rate is not None:
            return float(amount * rate)

    # Если курс не удалось получить или валюта не поддерживается — возвращаем 0.0
    return 0.0
