import logging
import os
from pathlib import Path

LOGS_DIR = Path(__file__).resolve().parent.parent / "logs"
LOGS_DIR.mkdir(exist_ok=True)

LOG_FORMAT = "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

def get_module_logger(module_name: str, log_filename: str) -> logging.Logger:
    """
    Возвращает настроенный логер для модуля.
    Лог перезаписывается при каждом запуске (mode='w').
    Уровень DEBUG и выше.
    """
    logger = logging.getLogger(module_name)
    logger.setLevel(logging.DEBUG)

    # Если хендлеры уже добавлены (например, при импорте в тестах), не дублируем
    if logger.handlers:
        return logger

    log_path = LOGS_DIR / f"{log_filename}.log"

    file_handler = logging.FileHandler(log_path, mode="w", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)

    formatter = logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger
