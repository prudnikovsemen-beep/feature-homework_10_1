from unittest.mock import patch
from pathlib import Path
import pytest
import json

from src.utils import read_operations


def test_read_operations_not_found():
    # Случай, когда файл вообще не существует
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
    # Важно: возвращаем строку, которая точно не распарсится как JSON
    mock_read.return_value = "not a json string at all"
    assert read_operations("data/operations.json") == []


@patch("pathlib.Path.read_text", side_effect=OSError("Permission denied"))
def test_read_operations_os_error(mock_read):
    # Этот тест специально вызывает OSError, чтобы покрыть ветку обработки ошибок
    result = read_operations("data/operations.json")
    assert result == []
    # mock_read должен был быть вызван ровно 1 раз
    mock_read.assert_called_once()


@patch("pathlib.Path.read_text")
def test_read_operations_json_decode_error_explicit(mock_read):
    # Если в коде есть отдельный json.loads и он может выбросить JSONDecodeError
    mock_read.return_value = "}"  # валидная строка, но невалидный JSON
    result = read_operations("data/operations.json")
    assert result == []
