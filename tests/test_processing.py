import pytest
from src.processing import process_data
from src.external_api import convert_transaction_to_rub


@pytest.fixture
def sample_transactions():
    return [
        {
            "id": 1,
            "category": "Продукты",
            "amount": 150.50,
            "currency": "RUB",
            "description": "Покупка в магазине у дома",
        },
        {
            "id": 2,
            "category": "Транспорт",
            "amount": 80.00,
            "currency": "RUB",
            "description": "Проездной билет",
        },
        {
            "id": 3,
            "category": "Электроника",
            "amount": 500.00,
            "currency": "EUR",
            "description": "Наушники",
        },
    ]


def test_process_data_converts_foreign_currency(sample_transactions, monkeypatch):
    # Мокаем convert_transaction_to_rub, чтобы не зависеть от реального API в тестах
    def mock_convert(amount, currency):
        if currency == "EUR":
            return 55000.0  # например, 500 EUR → 55 000 RUB
        return amount

    monkeypatch.setattr(
        "src.processing.convert_transaction_to_rub", mock_convert
    )

    result = process_data(sample_transactions)

    assert len(result) == 3
    # Проверяем, что транзакция в EUR была конвертирована
    eur_tx = next(t for t in result if t["id"] == 3)
    assert eur_tx["amount_rub"] == 55000.0


def test_process_data_keeps_rub_unchanged(sample_transactions, monkeypatch):
    def mock_convert(amount, currency):
        # Для RUB возвращаем то же самое
        return amount if currency == "RUB" else amount * 100

    monkeypatch.setattr(
        "src.processing.convert_transaction_to_rub", mock_convert
    )

    result = process_data(sample_transactions)

    rub_txs = [t for t in result if t["currency"] == "RUB"]
    for tx in rub_txs:
        assert tx["amount_rub"] == tx["amount"]
