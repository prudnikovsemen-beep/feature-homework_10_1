from unittest.mock import patch, MagicMock
import os

from src.external_api import get_exchange_rate

@patch("src.external_api.requests.get")
@patch.dict(os.environ, {"EXCHANGE_API_KEY": "test-key"}, clear=True)
def test_get_exchange_rate_uses_result_key(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = {"result": 90.5}
    mock_get.return_value = mock_response

    rate = get_exchange_rate("USD")
    assert rate == 90.5
    mock_get.assert_called_once()


@patch("src.external_api.requests.get")
@patch.dict(os.environ, {"EXCHANGE_API_KEY": "test-key"}, clear=True)
def test_get_exchange_rate_returns_zero_if_no_result_key(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = {"other_key": 90.5}
    mock_get.return_value = mock_response

    rate = get_exchange_rate("USD")
    assert rate == 0.0


@patch("src.external_api.requests.get")
def test_get_exchange_rate_returns_zero_when_no_api_key(mock_get):
    # Ключ не задан
    rate = get_exchange_rate("USD")
    assert rate == 0.0
    mock_get.assert_not_called()
