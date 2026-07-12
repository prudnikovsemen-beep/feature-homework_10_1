import json
from pathlib import Path
from typing import List, Dict, Any

def read_operations(file_path: str) -> List[Dict[str, Any]]:
    """
    Прочитать JSON-файл с операциями и вернуть список транзакций.

    Если файл не найден, пуст, не является списком или содержит невалидный JSON,
    возвращает пустой список.

    :param file_path: путь к JSON-файлу.
    :return: список словарей с данными транзакций.
    """
    path = Path(file_path)

    if not path.is_file():
        return []

    try:
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            return []

        data = json.loads(content)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []
