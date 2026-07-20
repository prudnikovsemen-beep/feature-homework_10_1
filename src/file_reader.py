import csv
import pandas as pd
from typing import List, Dict, Any


def read_operations_from_csv(file_path: str) -> List[Dict[str, Any]]:
    """
    Считывает финансовые операции из CSV-файла.

    Args:
        file_path: Путь к CSV-файлу.

    Returns:
        Список словарей, где каждый словарь — одна транзакция.
    """
    operations: List[Dict[str, Any]] = []
    with open(file_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            operations.append(row)
    return operations


def read_operations_from_excel(file_path: str) -> List[Dict[str, Any]]:
    """
    Считывает финансовые операции из Excel-файла (.xlsx).

    Args:
        file_path: Путь к Excel-файлу.

    Returns:
        Список словарей, где каждый словарь — одна транзакция.
    """
    df = pd.read_excel(file_path)
    # to_dict(orient="records") даёт список словарей
    return df.to_dict(orient="records")
