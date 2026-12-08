import logging
import os

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

log_dir = os.path.join(os.path.dirname(__file__), "..", "logs")
os.makedirs(log_dir, exist_ok=True)

file_handler = logging.FileHandler(
    os.path.join(log_dir, "masks.log"),
    mode="w",
    encoding="utf-8"
)

logger.addHandler(file_handler)

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)

"""Функции для маскирования номеров карт и счетов."""

def get_mask_card_number(card_number: str) -> str:
    """Возвращает замаскированный номер банковской карты."""
    masked_number = card_number[:4] + " " + card_number[4:6] + "** **** " + card_number[-4:]
    logger.info("Номер банковской карты успешно замаскирован")
    return masked_number


def get_mask_account(account_number: str) -> str:
    """Возвращает замаскированный номер банковского счёта."""
    masked_account = "**" + account_number[-4:]
    logger.info("Номер банковского счета успешно замаскирован")
    return masked_account
