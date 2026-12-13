"""Проверки статистического режима CLI."""

import argparse
import unittest

import main


class TestStatsMode(unittest.TestCase):
    def test_stats_mode_reports_summary_and_returns_data(self) -> None:
        args = argparse.Namespace(
            to_fahrenheit=False,
            min_mm=None,
            reference=None,
            verbose=False,
        )
        with self.assertLogs("weathercli", level="INFO") as output:
            result = main.mode_stats([1.0, 2.0, 3.0, 4.0], args)

        self.assertEqual(result, [1.0, 2.0, 3.0, 4.0])
        messages = "\n".join(output.output)
        self.assertIn("Количество значений: 4", messages)
        self.assertIn("Минимум: 1.0", messages)
        self.assertIn("Максимум: 4.0", messages)
        self.assertIn("Среднее: 2.5", messages)
        self.assertIn("Медиана: 2.5", messages)

    def test_stats_mode_handles_empty_data(self) -> None:
        args = argparse.Namespace(
            to_fahrenheit=False,
            min_mm=None,
            reference=None,
            verbose=False,
        )
        with self.assertLogs("weathercli", level="WARNING") as output:
            result = main.mode_stats([], args)

        self.assertEqual(result, [])
        self.assertTrue(
            any("Статистика не рассчитана" in message for message in output.output)
        )


if __name__ == "__main__":
    unittest.main()
