from typing import List, Dict, Any
from src.external_api import convert_transaction_to_rub


def process_data(raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Обрабатывает сырые данные: конвертирует суммы в рубли, если валюта отличается.
    Добавляет поле amount_rub с конвертированной суммой.
    """
    print("⚙️ Обработка данных (конвертация валют)...")
    processed = []

    for transaction in raw_data:
        amount = transaction.get("amount", 0.0)
        currency = transaction.get("currency", "RUB")

        if currency != "RUB":
            final_amount = convert_transaction_to_rub(amount, currency)
        else:
            final_amount = amount

        final_amount_rounded = round(final_amount, 2)

        processed_tx = transaction.copy()

        # Добавляем поле amount_rub — его ждут тесты
        processed_tx["amount_rub"] = final_amount_rounded

        # Оставляем твою логику с заменой amount и original_currency
        processed_tx["amount"] = final_amount_rounded
        processed_tx["original_currency"] = currency

        processed.append(processed_tx)

    print(f"✅ Обработано {len(processed)} транзакций.")
    return processed
