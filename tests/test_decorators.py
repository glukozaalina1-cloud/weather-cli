"""Проверки декораторов и метаданных."""

# Позволяет запускать unittest из корня без предварительной установки пакета.
from pathlib import Path
import sys

_SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))


from contextlib import redirect_stdout
from io import StringIO
import unittest

from weathercli.decorators import count_calls, log_calls, retry


class TestDecorators(unittest.TestCase):
    """Декораторы задания 2."""

    def test_log_and_metadata(self) -> None:
        @log_calls
        def add(a: int, b: int = 1) -> int:
            """Сумма."""
            return a + b

        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(add(2, b=3), 5)
        self.assertIn("add", output.getvalue())
        self.assertIn("Результат: 5", output.getvalue())
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Сумма.")

    def test_independent_counters(self) -> None:
        @count_calls
        def first() -> None:
            """Первая функция."""

        @count_calls
        def second() -> None:
            """Вторая функция."""

        first()
        first()
        second()
        self.assertEqual(first.call_count, 2)
        self.assertEqual(second.call_count, 1)
        self.assertEqual(first.__name__, "first")

    def test_retry_success_and_last_error(self) -> None:
        attempts = 0

        @retry(times=3)
        def unstable() -> str:
            """Успех с третьей попытки."""
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise ValueError("Повтор")
            return "ok"

        self.assertEqual(unstable(), "ok")
        self.assertEqual(attempts, 3)
        self.assertEqual(unstable.__name__, "unstable")
        errors = [ValueError("1"), ValueError("2"), ValueError("3")]

        @retry(times=3)
        def failing() -> None:
            """Всегда ошибка."""
            raise errors.pop(0)

        last_error = errors[-1]
        with self.assertRaises(ValueError) as caught:
            failing()
        self.assertIs(caught.exception, last_error)
        self.assertEqual(errors, [])
