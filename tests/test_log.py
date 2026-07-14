import os
import tempfile
from src.decorators import log


@log()
def add(a: int, b: int) -> int:
    return a + b


@log(filename="test.log")
def div(a: int, b: int) -> float:
    return a / b


@log()
def raise_error(x: int) -> None:
    if x < 0:
        raise ValueError("x must be non-negative")


class TestLogConsole:
    def test_success_console(self, capsys) -> None:
        add(2, 3)
        captured = capsys.readouterr()
        assert "add ok" in captured.out
        assert "Result: 5" in captured.out

    def test_error_console(self, capsys) -> None:
        try:
            raise_error(-1)
        except ValueError:
            pass
        captured = capsys.readouterr()
        assert "raise_error error: ValueError" in captured.out


class TestLogFile:
    def test_success_file(self) -> None:
        tmp = tempfile.NamedTemporaryFile(mode="w+", delete=False, suffix=".log")
        tmp.close()
        filename = tmp.name

        @log(filename=filename)
        def sub(a: int, b: int) -> int:
            return a - b

        sub(10, 3)

        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()

        os.unlink(filename)
        assert "sub ok" in content
        assert "Result: 7" in content

    def test_error_file(self) -> None:
        tmp = tempfile.NamedTemporaryFile(mode="w+", delete=False, suffix=".log")
        tmp.close()
        filename = tmp.name

        @log(filename=filename)
        def bad() -> None:
            1 / 0

        try:
            bad()
        except ZeroDivisionError:
            pass

        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()

        os.unlink(filename)
        assert "bad error: ZeroDivisionError" in content
