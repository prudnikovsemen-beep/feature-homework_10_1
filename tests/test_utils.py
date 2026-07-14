from unittest.mock import patch, mock_open
from pathlib import Path
import pytest

from src.utils import read_operations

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
    mock_read.return_value = "{not valid json}"
    assert read_operations("data/operations.json") == []
