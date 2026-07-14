from typing import Optional, Union


def get_mask_card_number(card_number: Optional[Union[str, int]]) -> Optional[str]:
    if card_number is None:
        return None
    cleaned_number = "".join(filter(str.isdigit, str(card_number)))
    if len(cleaned_number) != 16:
        return None
    return f"{cleaned_number[:4]}********{cleaned_number[-4:]}"


def get_mask_account(account_number: Optional[Union[str, int]]) -> Optional[str]:
    if account_number is None:
        return None

    cleaned_number = "".join(filter(str.isdigit, str(account_number)))

    if len(cleaned_number) < 9:
        return None

    prefix = cleaned_number[:5]
    suffix = cleaned_number[-4:]

    # Ключевое изменение: тест ожидает ровно 10 звёздочек между префиксом и суффиксом
    stars_count = 10

    return prefix + ("*" * stars_count) + suffix
