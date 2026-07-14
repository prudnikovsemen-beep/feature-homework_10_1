import json
from pathlib import Path
from typing import List, Dict, Any

def read_operations(file_path: str) -> List[Dict[str, Any]]:
    path = Path(file_path)
    if not path.exists():
        return []

    try:
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            return []
        data = json.loads(content)
        # Если JSON валиден, но не список — тоже возвращаем пустой список
        if isinstance(data, list):
            return data
        return []
    except (json.JSONDecodeError, OSError):
        return []
