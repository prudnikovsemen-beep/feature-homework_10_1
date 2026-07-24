import os
import requests
from typing import Dict, Any, List


def fetch_data() -> List[Dict[str, Any]]:
    """
    Имитация получения списка транзакций.
    Эта функция ОБЯЗАТЕЛЬНА для работы main.py.
    """
    print("📡 Загрузка данных транзакций (имитация)...")
    return [
        {"id": 1, "category": "Продукты", "amount": 150.50, "currency": "RUB", "description": "Покупка в магазине у дома"},
        {"id": 2, "category": "Транспорт", "amount": 80.00, "currency": "RUB", "description": "Проездной билет"},
        {"id": 3, "category": "Продукты", "amount": 320.00, "currency": "RUB", "description": "Заказ продуктов онлайн"},
        {"id": 4, "category": "Развлечения", "amount": 120.00, "currency": "USD", "description": "Билеты в кино"},
        {"id": 5, "category": "ЖКХ", "amount": 4500.00, "currency": "RUB", "description": "Оплата коммунальных услуг"},
        {"id": 6, "category": "Электроника", "amount": 500.00, "currency": "EUR", "description": "Наушники"},
    ]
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
