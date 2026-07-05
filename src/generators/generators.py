def filter_by_currency(transactions: list[dict], currency_code: str):
    """
    Возвращает итератор по транзакциям, где валюта совпадает с currency_code.

    :param transactions: список словарей транзакций
    :param currency_code: код валюты (например, "USD")
    :return: итератор по подходящим транзакциям
    """
    for transaction in transactions:
        amount = transaction.get("operationAmount", {})
        currency = amount.get("currency", {})
        if currency.get("code") == currency_code:
            yield transaction


def transaction_descriptions(transactions: list[dict]):
    """
    Генератор описаний транзакций.

    :param transactions: список словарей транзакций
    :return: генератор строк-описаний
    """
    for transaction in transactions:
        yield transaction.get("description", "")


def card_number_generator(start: int, stop: int):
    """
    Генератор номеров карт в формате XXXX XXXX XXXX XXXX.

    Генерирует номера от start до stop включительно.
    Каждый номер — 16 цифр, дополненных нулями слева.

    :param start: начальное число (включительно)
    :param stop: конечное число (включительно)
    :return: генератор строк с номерами карт
    """
    for number in range(start, stop + 1):
        # преобразуем в 16-значную строку с ведущими нулями
        s = f"{number:016d}"
        yield f"{s[0:4]} {s[4:8]} {s[8:12]} {s[12:16]}"