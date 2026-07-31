import pytest
from unittest.mock import patch
from pathlib import Path
from src.utils import (
    read_operations,
    some_util_function,
    search_operations,
    count_by_category,
)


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
    # Создадим файл, чтобы path.exists() вернул True, но чтение упадёт
    test_file.write_text("[]", encoding="utf-8")

    result = read_operations("data.json")
    assert result == []
    mock_read.assert_called_once()

    test_file.unlink(missing_ok=True)


@patch("pathlib.Path.read_text")
def test_read_operations_json_decode_error_explicit(mock_read):
    mock_read.return_value = "}"
    result = read_operations("data.json")
    assert result == []


def test_some_util_function():
    assert some_util_function(5) == 10
    assert some_util_function(-3) == -6


# --- Тесты для search_operations ---

@pytest.fixture
def sample_transactions():
    return [
        {
            "id": 1,
            "category": "Продукты",
            "amount": 150.50,
            "currency": "RUB",
            "description": "Покупка молока в магазине у дома",  # <-- вот здесь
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

def test_search_operations_finds_by_description(sample_transactions):
    results = search_operations(sample_transactions, "магазине")  # ищем по тому, что есть в описании
    assert len(results) == 1
    assert results[0]["id"] == 1


def test_search_operations_case_insensitive(sample_transactions):
    results = search_operations(sample_transactions, "ПРОДУКТЫ")
    products = [t for t in results if t["category"] == "Продукты"]
    assert len(products) == 1


def test_search_operations_no_matches(sample_transactions):
    results = search_operations(sample_transactions, "ипотека")
    assert results == []


def test_search_operations_handles_missing_fields(sample_transactions):
    data = [
        {"id": 4, "description": None},
        {"id": 5, "category": None},
        {"id": 6},  # вообще без полей
    ]
    results = search_operations(data, "что-то")
    # Функция не должна падать, даже если полей нет
    assert isinstance(results, list)


# --- Тесты для count_by_category ---

def test_count_by_category_all_categories(sample_transactions):
    stats = count_by_category(sample_transactions)
    assert isinstance(stats, dict)
    assert stats.get("Продукты", 0) == 1
    assert stats.get("Транспорт", 0) == 1
    assert stats.get("Электроника", 0) == 1


def test_count_by_category_single_filter(sample_transactions):
    count = count_by_category(sample_transactions, category_filter="Транспорт")
    assert count == 1


def test_count_by_category_unknown_category(sample_transactions):
    count = count_by_category(sample_transactions, category_filter="Ипотека")
    assert count == 0
