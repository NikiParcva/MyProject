import json


def load_transactions(file_path: str) -> list[dict]:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            transactions = json.load(file)
        if isinstance(transactions, list):
            return transactions
        return []

    except (FileNotFoundError, json.JSONDecodeError):
        return []