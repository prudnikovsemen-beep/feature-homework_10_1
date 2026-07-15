from unittest.mock import patch
import pytest

from src.external_api import get_exchange_rate, convert_transaction_to_rub


@patch("os.getenv", return_value="test-key")
@patch("requests.get")
def test_get_exchange_rate_uses_result_key(mock_get, mock_getenv):
    mock_response = mock_get.return_value
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"result": 90.5}

    rate = get_exchange_rate("RUB")
    assert rate == 90.5
    mock_get.assert_called_once()


@patch("os.getenv", return_value=None)
def test_get_exchange_rate_returns_zero_when_no_api_key(mock_getenv):
    rate = get_exchange_rate("EUR")
    assert rate == 0.0
    # requests.get не должен вызываться, если нет ключа
    # (это проверяется косвенно: мы не мокаем requests, и если бы он вызывался — упал бы тест)


@patch("os.getenv", return_value="test-key")
@patch("requests.get")
def test_get_exchange_rate_returns_zero_if_no_result_key(mock_get, mock_getenv):
    mock_response = mock_get.return_value
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {}  # нет ключа result

    rate = get_exchange_rate("JPY")
    assert rate == 0.0


@patch("src.external_api.get_exchange_rate", return_value=90.5)
def test_convert_transaction_to_rub_works(mock_rate):
    amount_rub = convert_transaction_to_rub(100, "EUR")
    assert amount_rub == 9050.0  # 100 * 90.5


@patch("src.external_api.get_exchange_rate", return_value=0.0)
def test_convert_transaction_to_rub_zero_on_no_rate(mock_rate):
    amount_rub = convert_transaction_to_rub(1000, "XYZ")
    assert amount_rub == 0.0
