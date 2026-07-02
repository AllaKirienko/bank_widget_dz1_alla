from src.bank_widget_dz1_alla.masks.masks import get_mask_card_number, get_mask_account
from datetime import datetime


def mask_account_card(data: str) -> str:
    if not data or len(data.split()) < 2:
        raise ValueError("Некорректный ввод")

    parts = data.split()
    number = parts[-1]
    name = " ".join(parts[:-1])

    if name.lower().startswith("счет"):
        return f"{name} {get_mask_account(number)}"
    else:
        return f"{name} {get_mask_card_number(number)}"


def get_date(date_str: str) -> str:
    return datetime.fromisoformat(date_str).strftime("%d.%m.%Y")
# final version ready
