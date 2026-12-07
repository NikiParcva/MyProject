import json
from unittest import result

from src.utils import load_transactions


def test_load_transactions_returns_list_of_dicts(tmp_path):
    data = [
        {"id": 1, "amount": 100},
        {"id": 2, "amount": 200},
    ]

    file_path = tmp_path / "operations.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file)

    result = load_transactions(file_path)

    assert result == data


def test_load_transactions_returns_empty_list(tmp_path):
    data = []

    file_path = tmp_path / "operations.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file)

    result = load_transactions(file_path)

    assert result == []


def test_load_transactions_returns_empty_dict_when_no_file(tmp_path):
    file_path = tmp_path / "missing.json"

    result = load_transactions(file_path)

    assert result == []


def test_load_transactions_when_file_is_empty(tmp_path):
    file_path = tmp_path / "operations.json"

    with open(file_path, "w", encoding="utf-8") as file:
        pass

    assert load_transactions(file_path) == []


def test_load_transactions_when_file_is_dict(tmp_path):

    data = {"id": 1, "amount": 100}

    file_path = tmp_path / "operations.json"
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file)

    assert load_transactions(file_path) == []


