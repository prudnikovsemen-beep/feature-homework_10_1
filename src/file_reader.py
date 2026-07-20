import csv
import pandas as pd
from typing import List, Dict, Any, cast


def read_operations_from_csv(file_path: str) -> List[Dict[str, Any]]:
    """
    Считывает финансовые операции из CSV-файла.

    Args:
        file_path: Путь к CSV-файлу.

    Returns:
        Список словарей, где каждый словарь — одна транзакция.
    """
    operations: List[Dict[str, Any]] = []
    try:
        with open(file_path, mode="r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                operations.append(row)
    except (FileNotFoundError, OSError, csv.Error):
        # Возвращаем пустой список при ошибках чтения — в соответствии с требованиями проекта
        return []

    return operations


def read_operations_from_excel(file_path: str) -> List[Dict[str, Any]]:
    """
    Считывает финансовые операции из Excel-файла (.xlsx).

    Args:
        file_path: Путь к Excel-файлу.

    Returns:
        Список словарей, где каждый словарь — одна транзакция.
    """
    try:
        df = pd.read_excel(file_path)
        # cast нужен, чтобы mypy принял list[dict[Hashable, Any]] как list[dict[str, Any]]
        return cast(List[Dict[str, Any]], df.to_dict(orient="records"))
    except Exception:
        # При любой ошибке чтения Excel возвращаем пустой список
        return []
