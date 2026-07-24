from unittest.mock import patch
from pathlib import Path
from src.utils import (
    read_operations,
    process_bank_search,
    process_bank_operations,
)


def test_process_bank_search_matches():
    data = [
        {"description": "Перевод с карты на карту"},
        {"description": "Оплата в магазине"},
    ]
    assert len(process_bank_search(data, "перевод")) == 1
    assert len(process_bank_search(data, "магазин")) == 1


def test_process_bank_search_case_insensitive():
    data = [{"description": "ПЕРЕВОД НА СЧЕТ"}]
    assert len(process_bank_search(data, "перевод")) == 1


def test_process_bank_search_empty_query():
    data = [{"description": "любая операция"}]
    assert process_bank_search(data, "") == data


def test_process_bank_search_no_matches():
    data = [
        {"description": "Перевод с карты на карту"},
        {"description": "Оплата в магазине"},
    ]
    assert process_bank_search(data, "ипотека") == []


def test_process_bank_search_missing_or_non_string_description():
    data = [
        {"description": None},
        {"description": 12345},
        {"no_description_field": "что-то"},
    ]
    assert process_bank_search(data, "перевод") == []


def test_process_bank_operations_counts():
    data = [
        {"description": "перевод организации"},
        {"description": "оплата в магазине"},
        {"description": "внутренний перевод"},
    ]
    cats = ["перевод", "оплата"]
    res = process_bank_operations(data, cats)
    assert res["перевод"] == 2
    assert res["оплата"] == 1


def test_process_bank_operations_category_not_found():
    data = [
        {"description": "перевод организации"},
        {"description": "оплата в магазине"},
    ]
    cats = ["ипотека", "аренда"]
    res = process_bank_operations(data, cats)
    assert res["ипотека"] == 0
    assert res["аренда"] == 0


def test_process_bank_operations_single_category_per_operation():
    data = [{"description": "внутренний перевод и оплата услуг"}]
    cats = ["перевод", "оплата"]
    res = process_bank_operations(data, cats)
    total = res["перевод"] + res["оплата"]
    assert total == 1


def test_read_operations_not_found():
    assert read_operations("nonexistent.json") == []


@patch("pathlib.Path.read_text")
def test_read_operations_valid_json(mock_read):
    mock_read.return_value = '[{"id": 1, "amount": 100, "currency": "RUB"}]'
    result = read_operations("data/operations.json")
    assert len(result) == 1
    assert result[0]["id"] == 1


@patch("pathlib.Path.read_text")
def test_read_operations_empty_file(mock_read):
    mock_read.return_value = ""
    assert read_operations("data/operations.json") == []


@patch("pathlib.Path.read_text")
def test_read_operations_invalid_json(mock_read):
    mock_read.return_value = "not a json string at all"
    assert read_operations("data.json") == []


@patch("pathlib.Path.read_text", side_effect=OSError("Permission denied"))
def test_read_operations_os_error(mock_read):
    test_file = Path("data.json")
    test_file.write_text("[]", encoding="utf-8")  # файл существует

    result = read_operations("data.json")
    assert result == []
    mock_read.assert_called_once()

    test_file.unlink(missing_ok=True)


@patch("pathlib.Path.read_text")
def test_read_operations_json_decode_error_explicit(mock_read):
    mock_read.return_value = "}"
    result = read_operations("data.json")
    assert result == []
