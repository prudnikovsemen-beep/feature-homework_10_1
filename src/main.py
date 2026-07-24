from src.external_api import fetch_data
from src.processing import process_data
from src.logging_config import setup_logging


def main():
    # Инициализация логгера
    setup_logging()

    # Основная логика
    try:
        data = fetch_data()
        result = process_data(data)
        print(f"Обработка завершена. Результат: {result}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
