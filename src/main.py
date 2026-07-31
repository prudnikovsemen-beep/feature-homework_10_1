import sys
from src.logging_config import get_module_logger
from src.external_api import fetch_data
from src.processing import process_data
from src.utils import search_operations, count_by_category


def main():
    logger = get_module_logger("main", "main_run")

    print("--- Финансовый анализатор запущен ---")
    logger.info("Приложение запущено.")

    try:
        raw_data = fetch_data()
        data = process_data(raw_data)
        msg = f"Успешно загружено и обработано {len(data)} операций."
        print(msg)
        logger.info(msg)
    except Exception as e:
        error_msg = f"Ошибка загрузки данных: {e}"
        print(error_msg)
        logger.error(error_msg)
        sys.exit(1)

    while True:
        print("\n--- Меню ---")
        print("1. Поиск операций по строке")
        print("2. Подсчёт операций по категориям")
        print("3. Выход")

        choice = input("Ваш выбор (1/2/3): ").strip()

        if choice == "1":
            query = input("Введите строку для поиска: ").strip()
            if not query:
                print("⚠️ Строка поиска не может быть пустой.")
                continue
            results = search_operations(data, query)
            if not results:
                print("🔍 Ничего не найдено.")
            else:
                print(f"📋 Найдено операций: {len(results)}")
                for op in results[:5]:
                    print(f"   - Категория: {op.get('category', 'N/A')}, Сумма: {op.get('amount', 0)} руб.")

        elif choice == "2":
            category = input("Введите категорию (или оставьте пустым для всех): ").strip()
            stats = count_by_category(data, category)
            print("\n--- Статистика ---")
            if isinstance(stats, dict):
                for cat, count in stats.items():
                    print(f"   {cat}: {count} операций")
            else:
                print(f"   Всего операций: {stats}")

        elif choice == "3":
            print("👋 До свидания!")
            logger.info("Приложение завершено.")
            break
        else:
            print("⚠️ Неверный выбор, попробуйте снова.")


if __name__ == "__main__":
    main()
