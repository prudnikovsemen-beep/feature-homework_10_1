from typing import Any, Dict, Generator, Iterable


def filter_by_currency(
    transactions: Iterable[Dict[str, Any]],
    currency_code: str,
) -> Generator[Dict[str, Any], None, None]:
    """
    Возвращает итератор по транзакциям, где валюта совпадает с currency_code.

    :param transactions: список или итерируемый объект словарей транзакций
    :param currency_code: код валюты (например, "USD")
    :return: генератор по подходящим транзакциям
    """
    for transaction in transactions:
        amount = transaction.get("operationAmount", {})
        currency = amount.get("currency", {})
        if currency.get("code") == currency_code:
            yield transaction


def transaction_descriptions(
    transactions: Iterable[Dict[str, Any]],
) -> Generator[str, None, None]:
    """
    Генератор описаний транзакций.

    :param transactions: итерируемый объект словарей транзакций
    :return: генератор строк-описаний
    """
    for transaction in transactions:
        yield transaction.get("description", "")


def card_number_generator(
    start: int,
    stop: int,
) -> Generator[str, None, None]:
    """
    Генератор номеров карт в формате XXXX XXXX XXXX XXXX.

    Генерирует номера от start до stop включительно.
    Каждый номер — 16 цифр, дополненных нулями слева.

    :param start: начальное число (включительно)
    :param stop: конечное число (включительно)
    :return: генератор строк с номерами карт
    """
    for number in range(start, stop + 1):
        s = f"{number:016d}"
        yield f"{s[0:4]} {s[4:8]} {s[8:12]} {s[12:16]}"
