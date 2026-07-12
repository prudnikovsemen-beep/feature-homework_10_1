# tests/test_external_api.py
from typing import Any
from unittest.mock import patch

from src.external_api import get_exchange_rate, convert_transaction_to_rub


class MockResponse:
    def __init__(self, json_data: dict[str, Any], status_code: int = 200) -> None:
        self._json_data = json_data
        self.status_code = status_code

    def json(self) -> dict[str, Any]:
        return self._json_data

    def raise_for_status(self) -> None:
        pass


@patch("src.external_api.os.getenv")
@patch("src.external_api.requests.get")
def test_get_exchange_rate_uses_result_key(mock_get: Any, mock_getenv: Any) -> None:
    # Даём фейковый ключ, чтобы пройти проверку `if not api_key`
    mock_getenv.return_value = "fake_key_for_tests"
    mock_get.return_value = MockResponse({"result": 85.7})

    rate = get_exchange_rate("EUR")
    assert rate == 85.7
    mock_get.assert_called_once()


@patch("src.external_api.os.getenv")
@patch("src.external_api.requests.get")
def test_get_exchange_rate_returns_zero_if_no_result_key(
    mock_get: Any, mock_getenv: Any
) -> None:
    mock_getenv.return_value = "fake_key_for_tests"
    # В ответе нет ключа "result", функция должна вернуть 0.0
    mock_get.return_value = MockResponse(
        {"rates": {"EUR": 85.7}, "success": True}
    )

    rate = get_exchange_rate("EUR")
    assert rate == 0.0
    mock_get.assert_called_once()


@patch("src.external_api.os.getenv")
@patch("src.external_api.requests.get")
def test_get_exchange_rate_returns_zero_when_no_api_key(
    mock_get: Any, mock_getenv: Any
) -> None:
    # Специально возвращаем None, чтобы проверить ранний выход функции
    mock_getenv.return_value = None
    mock_get.side_effect = Exception("Should not be called")

    rate = get_exchange_rate("EUR")
    assert rate == 0.0
    # Запрос к API не должен быть сделан
    mock_get.assert_not_called()


@patch("src.external_api.get_exchange_rate")
def test_convert_transaction_to_rub_works(mock_rate: Any) -> None:
    mock_rate.return_value = 90.0
    tx: dict[str, Any] = {"amount": 100, "currency": "USD"}
    result = convert_transaction_to_rub(tx)
    assert result == 9000.0


@patch("src.external_api.get_exchange_rate")
def test_convert_transaction_to_rub_rub_no_conversion(mock_rate: Any) -> None:
    tx: dict[str, Any] = {"amount": 500, "currency": "RUB"}
    result = convert_transaction_to_rub(tx)
    mock_rate.assert_not_called()
    assert result == 500.0
