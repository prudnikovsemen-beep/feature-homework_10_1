from typing import Final, Optional, Union

import logging

from .logging_config import get_module_logger

logger: Final[logging.Logger] = get_module_logger("masks", "masks")


def get_mask_card_number(card_number: Optional[Union[str, int]]) -> Optional[str]:
    logger.debug("Вызов get_mask_card_number с card_number=%s", card_number)

    if card_number is None:
        logger.info("get_mask_card_number: card_number равен None, возвращаем None")
        return None

    cleaned_number = "".join(filter(str.isdigit, str(card_number)))

    if len(cleaned_number) != 16:
        logger.warning(
            "get_mask_card_number: некорректная длина номера карты (%d вместо 16), возвращаем None",
            len(cleaned_number),
        )
        return None

    masked = f"{cleaned_number[:4]}********{cleaned_number[-4:]}"
    logger.info(
        "get_mask_card_number успешно выполнен, результат=%s",
        masked,
    )
    return masked


def get_mask_account(account_number: Optional[Union[str, int]]) -> Optional[str]:
    logger.debug("Вызов get_mask_account с account_number=%s", account_number)

    if account_number is None:
        logger.info("get_mask_account: account_number равен None, возвращаем None")
        return None

    cleaned_number = "".join(filter(str.isdigit, str(account_number)))

    if len(cleaned_number) < 9:
        logger.warning(
            "get_mask_account: некорректная длина номера счёта (%d, требуется >=9), возвращаем None",
            len(cleaned_number),
        )
        return None

    prefix = cleaned_number[:5]
    suffix = cleaned_number[-4:]
    stars_count = 10

    result = prefix + ("*" * stars_count) + suffix
    logger.info(
        "get_mask_account успешно выполнен, результат=%s",
        result,
    )
    return result


def mask_card_number(card: str) -> str:
    logger.debug("Вызов mask_card_number с card=%s", card)

    try:
        if not card or len(card) < 4:
            error_msg = "Некорректный номер карты"
            logger.error(
                "mask_card_number: %s (card=%s)",
                error_msg,
                card,
                exc_info=False,
            )
            raise ValueError(error_msg)

        masked = "*" * (len(card) - 4) + card[-4:]
        logger.info(
            "mask_card_number успешно выполнен, результат=%s",
            masked,
        )
        return masked
    except Exception as e:
        logger.error(
            "Ошибка в mask_card_number: %s",
            e,
            exc_info=True,
        )
        raise
