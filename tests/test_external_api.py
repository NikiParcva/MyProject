from src.external_api import convert_to_rub, get_exchange_rates
from unittest.mock import Mock, patch
import pytest
import requests


@patch("src.external_api.get_exchange_rates")
def test_convert_usd_to_rub(mock_rates):
    mock_rates.return_value = {
        "USD": 1.1,
        "RUB": 90.0,
        "EUR": 1.0
    }

    transaction = {
        "operationAmount": {
            "amount": "100",
            "currency": {
                "code": "USD"
            }
        }
    }

    result = convert_to_rub(transaction)

    assert result == 100 * 90 / 1.1


@patch("src.external_api.get_exchange_rates")
def test_convert_eur_to_rub(mock_rates):
    mock_rates.return_value = {
        "USD": 1.1,
        "RUB": 90.0,
        "EUR": 1.0
    }

    transaction = {
        "operationAmount": {
            "amount": "122",
            "currency": {
                "code": "EUR"
            }
        }
    }

    result = convert_to_rub(transaction)

    assert result == 122 * 90


@patch("src.external_api.get_exchange_rates")
def test_rub_returns_only(mock_rates):

    transaction = {
        "operationAmount": {
            "amount": "500",
            "currency": {
                "code": "RUB"
            }
        }
    }

    result = convert_to_rub(transaction)
    assert result == 500.0
    mock_rates.assert_not_called()


def test_invalid_currency():

    transaction = {
        "operationAmount": {
            "amount": "500",
            "currency": {
                "code": "GBP"
            }
        }
    }

    with pytest.raises(ValueError):
        convert_to_rub(transaction)


@patch("src.external_api.requests.get")
def test_get_exchange_rates(mock_get):
    mock_response = Mock()

    expected_rates = {
        "USD": 1.1,
        "RUB": 90.0,
        "EUR": 1.0
    }

    mock_response.json.return_value = {"rates": expected_rates}
    mock_get.return_value = mock_response

    result = get_exchange_rates()

    assert result == expected_rates
    mock_get.assert_called_once()


@patch("src.external_api.requests.get")
def test_get_exchange_rates_http_error(mock_get):
    mock_response = Mock()

    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError

    mock_get.return_value = mock_response

    with pytest.raises(requests.exceptions.HTTPError):
        get_exchange_rates()