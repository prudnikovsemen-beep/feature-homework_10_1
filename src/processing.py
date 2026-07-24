from typing import List, Dict, Any
from src.external_api import convert_transaction_to_rub


def process_data(raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Обрабатывает сырые данные: конвертирует суммы в рубли, если валюта отличается.
    """
    print("⚙️ Обработка данных (конвертация валют)...")
    processed = []

    for transaction in raw_data:
        amount = transaction.get("amount", 0.0)
        currency = transaction.get("currency", "RUB")

        final_amount = amount

        # Если валюта не RUB, конвертируем
        if currency != "RUB":
            final_amount = convert_transaction_to_rub(amount, currency)
            # Можно добавить лог: print(f"Конвертировано {amount} {currency} -> {final_amount} RUB")

        # Создаем новую запись с уже обработанной суммой
        processed_tx = transaction.copy()
        processed_tx["amount"] = round(final_amount, 2)
        processed_tx["original_currency"] = currency  # Сохраняем исходную валюту для истории

        processed.append(processed_tx)

    print(f"✅ Обработано {len(processed)} транзакций.")
    return processed
