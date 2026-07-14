# src/decorators/log.py
import functools
import time
from typing import Any, Callable, Optional, TypeVar

# TypeVar нужен, чтобы сохранить тип возвращаемого значения функции при декорировании
F = TypeVar("F", bound=Callable[..., Any])


def log(filename: Optional[str] = None) -> Callable[[F], F]:
    """
    Декоратор для логирования вызова функции.

    Логирует:
      - имя функции, аргументы, результат при успехе;
      - имя функции, тип и текст ошибки, входные параметры при ошибке.

    Если filename не задан — выводит в консоль, иначе пишет в файл.

    :param filename: имя файла для логов (опционально).
    :return: декоратор.
    """

    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            start_time = time.perf_counter()
            func_name = func.__name__

            def write_log(message: str) -> None:
                if filename is None:
                    print(message)
                else:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(message + "\n")

            try:
                result = func(*args, **kwargs)
                elapsed = time.perf_counter() - start_time
                write_log(
                    f"{func_name} ok. Result: {result!r}. "
                    f"Time: {elapsed:.6f}s. Inputs: {args!r}, {kwargs!r}"
                )
                return result
            except Exception as e:
                elapsed = time.perf_counter() - start_time
                write_log(
                    f"{func_name} error: {type(e).__name__}: {e}. "
                    f"Time: {elapsed:.6f}s. Inputs: {args!r}, {kwargs!r}"
                )
                raise

        return wrapper  # type: ignore[return-value]

    return decorator

