import os
import requests

def get_exchange_rate(currency_code: str) -> float:
    api_key = os.getenv("EXCHANGE_API_KEY")
    if not api_key:
        return 0.0

    url = "https://api.apilayer.com/exchangerates_data/convert"
    params = {
        "from": "USD",
        "to": currency_code,
        "amount": 1,
    }
    headers = {
        "apikey": api_key,
    }

    try:
        resp = requests.get(url, params=params, headers=headers, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        # По документации: результат в поле result
        return float(data.get("result", 0.0))
    except Exception:
        return 0.0
