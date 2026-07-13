# src/utils.py
import json
from typing import List, Dict, Any

def read_operations(file_path: str) -> List[Dict[str, Any]]:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            # На всякий случай убедимся, что это список словарей
            if isinstance(data, list):
                return data
            return []
    except FileNotFoundError:
        # Файл не найден — возвращаем пустой список
        return []
    except json.JSONDecodeError:
        # Невалидный JSON — тоже пустой список
        return []
    except Exception:
        # Любая другая ошибка (права доступа и т.п.) — тоже безопасно
        return []
