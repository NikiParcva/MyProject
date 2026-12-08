import json
import logging
import os

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

log_dir = os.path.join(os.path.dirname(__file__), "..", "logs")
os.makedirs(log_dir, exist_ok=True)

file_handler = logging.FileHandler(
    os.path.join(log_dir, "utils.log"),
    mode="w",
    encoding="utf-8"
)

logger.addHandler(file_handler)

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)


def load_transactions(file_path: str) -> list[dict]:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            transactions = json.load(file)
        if isinstance(transactions, list):
            logger.info("Входящие транзакции были успешно загружены")
            return transactions
        return []


    except FileNotFoundError:
        logger.error("Файл не найден")
        return []

    except json.JSONDecodeError:
        logger.error("Ошибка декодирования JSON")
        return []