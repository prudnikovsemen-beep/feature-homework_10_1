import json
from pathlib import Path
from typing import Final, List, Dict, Any, Optional
import logging

from .logging_config import get_module_logger

logger: Final[logging.Logger] = get_module_logger("utils", "utils")


def read_operations(file_path: str) -> List[Dict[str, Any]]:
    path = Path(file_path)
    logger.debug("Чтение операций из файла: %s", file_path)

    if not path.exists():
        logger.warning("Файл не найден: %s, возвращаем пустой список", file_path)
        return []

    try:
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            logger.info("Файл пуст: %s, возвращаем пустой список", file_path)
            return []

        data = json.loads(content)
        if isinstance(data, list):
            logger.info(
                "Файл успешно прочитан: %s, количество операций: %d",
                file_path,
                len(data),
            )
            return data

        logger.error(
            "Некорректная структура JSON в файле %s: ожидается список, получено %s",
            file_path,
            type(data).__name__,
        )
        return []
    except json.JSONDecodeError as e:
        logger.error(
            "Ошибка декодирования JSON в файле %s: %s",
            file_path,
            e,
            exc_info=True,
        )
        return []
    except OSError as e:
        logger.error(
            "Ошибка доступа к файлу %s (OSError): %s",
            file_path,
            e,
            exc_info=True,
        )
        return []


def some_util_function(value: int) -> int:
    logger.debug("Вызов some_util_function с value=%s", value)
    try:
        result = value * 2
        logger.info("some_util_function успешно выполнен, результат=%s", result)
        return result
    except Exception as e:
        logger.error(
            "Ошибка в some_util_function: %s",
            e,
            exc_info=True,
        )
        raise


def search_operations(transactions: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    """
    Ищет операции по подстроке в description или category.
    Регистр не учитывается.
    """
    query_lower = query.lower()
    results = []

    for tx in transactions:
        desc = str(tx.get("description", ""))
        category = str(tx.get("category", ""))

        if query_lower in desc.lower() or query_lower in category.lower():
            results.append(tx)

    return results


def count_by_category(transactions: List[Dict[str, Any]], category_filter: Optional[str] = None) -> Dict[str, int] | int:
    """
    Подсчитывает количество операций по категориям.

    Если category_filter пустой — возвращает словарь {категория: количество}.
    Если передан конкретный фильтр — возвращает просто число (количество для этой категории).
    """
    if category_filter:
        count = 0
        for tx in transactions:
            if tx.get("category") == category_filter:
                count += 1
        return count

    stats: Dict[str, int] = {}
    for tx in transactions:
        cat = tx.get("category", "Без категории")
        stats[cat] = stats.get(cat, 0) + 1

    return stats
