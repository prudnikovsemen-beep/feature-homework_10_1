import pytest
from src.generators import filter_by_currency, transaction_descriptions, card_number_generator


@pytest.fixture
def transactions():
    return [
        {
            "id": 939719570,
            "state": "EXECUTED",
            "date": "2018-06-30T02:08:58.425572",
            "operationAmount": {
                "amount": "9824.07",
                "currency": {"name": "USD", "code": "USD"},
            },
            "description": "Перевод организации",
            "from": "Счет 75106830613657916952",
            "to": "Счет 11776614605963066702",
        },
        {
            "id": 142264268,
            "state": "EXECUTED",
            "date": "2019-04-04T23:20:05.206878",
            "operationAmount": {
                "amount": "79114.93",
                "currency": {"name": "USD", "code": "USD"},
            },
            "description": "Перевод со счета на счет",
            "from": "Счет 19708645243227258542",
            "to": "Счет 75651667383060284188",
        },
        {
            "id": 873106923,
            "state": "EXECUTED",
            "date": "2019-03-23T01:09:46.296404",
            "operationAmount": {
                "amount": "43318.34",
                "currency": {"name": "руб.", "code": "RUB"},
            },
            "description": "Перевод со счета на счет",
            "from": "Счет 44812258784861134719",
            "to": "Счет 74489636417521191160",
        },
        {
            "id": 895315941,
            "state": "EXECUTED",
            "date": "2018-08-19T04:27:37.904916",
            "operationAmount": {
                "amount": "56883.54",
                "currency": {"name": "USD", "code": "USD"},
            },
            "description": "Перевод с карты на карту",
            "from": "Visa Classic 6831982476737658",
            "to": "Visa Platinum 8990922113665229",
        },
        {
            "id": 594226727,
            "state": "CANCELED",
            "date": "2018-09-12T21:27:25.241689",
            "operationAmount": {
                "amount": "67314.70",
                "currency": {"name": "руб.", "code": "RUB"},
            },
            "description": "Перевод организации",
            "from": "Visa Platinum 1246377376343588",
            "to": "Счет 14211924144426031657",
        },
    ]


class TestFilterByCurrency:
    @pytest.mark.parametrize(
        "currency,expected_count",
        [
            ("USD", 3),
            ("RUB", 2),
            ("EUR", 0),
        ],
    )
    def test_filter_counts(self, transactions, currency, expected_count):
        result = list(filter_by_currency(transactions, currency))
        assert len(result) == expected_count

    def test_empty_list(self):
        assert list(filter_by_currency([], "USD")) == []

    def test_no_matching_currency(self):
        assert list(filter_by_currency([{"operationAmount": {"currency": {"code": "EUR"}}}], "USD")) == []


class TestTransactionDescriptions:
    def test_all_descriptions_present(self, transactions):
        descriptions = list(transaction_descriptions(transactions))
        expected = [t["description"] for t in transactions]
        assert descriptions == expected

    def test_empty_list(self):
        assert list(transaction_descriptions([])) == []

    def test_missing_description_key(self):
        transactions = [{"id": 1}, {"description": "With desc"}]
        descriptions = list(transaction_descriptions(transactions))
        # по ТЗ: get("description", "") — значит, будет пустая строка
        assert descriptions == ["", "With desc"]


class TestCardNumberGenerator:
    @pytest.mark.parametrize(
        "start,stop,expected",
        [
            (1, 1, ["0000 0000 0000 0001"]),
            (1, 3, ["0000 0000 0000 0001", "0000 0000 0000 0002", "0000 0000 0000 0003"]),
            (9999999999999998, 9999999999999999, ["9999 9999 9999 9998", "9999 9999 9999 9999"]),
        ],
    )
    def test_range_and_format(self, start, stop, expected):
        result = list(card_number_generator(start, stop))
        assert result == expected

    def test_invalid_range(self):
        # если start > stop — генератор ничего не выдаст
        assert list(card_number_generator(5, 3)) == []
