import os
import requests
from typing import Dict, Any

def get_exchange_rate(currency_code: str) -> float:
    api_key = os.getenv("EXCHANGE_API_KEY")
    if not api_key:
        return 0.0

    url = "https://api.apilayer.com/exchangerates_data/convert"
    params: Dict[str, Any] = {
        "from": "USD",
        "to": currency_code,
        "amount": 1,
    }
    headers: Dict[str, str] = {
        "apikey": api_key,
    }

    try:
        resp = requests.get(
            url,
            params=params,          # <-- теперь без cast: mypy сам видит правильный тип
            headers=headers,
            timeout=5,
        )
        resp.raise_for_status()
        data = resp.json()
        # По документации: результат в поле result
        return float(data.get("result", 0.0))
    except Exception:
        return 0.0

def convert_transaction_to_rub(amount: float, currency_code: str) -> float:
    rate = get_exchange_rate(currency_code)
    if rate == 0.0:
        return 0.0
    return amount * rate
