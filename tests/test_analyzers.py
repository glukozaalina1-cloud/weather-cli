"""Проверки WeatherReport."""

# Позволяет запускать unittest из корня без предварительной установки пакета.
from pathlib import Path
import sys

_SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))


import unittest

from weathercli.analyzers import WeatherReport
from weathercli.factories import (
    create_pressure_normalizer, create_rainfall_filter,
)


class TestWeatherReport(unittest.TestCase):
    """Состояние и история отчёта."""

    def test_mutation_and_history(self) -> None:
        report = WeatherReport([1.0, 5.0, 10.0])
        self.assertIs(report(create_rainfall_filter(5.0)), report)
        report(create_pressure_normalizer(1.0))
        self.assertEqual(len(report), 2)
        self.assertEqual(report.data, [4.0, 9.0])
        self.assertEqual(report.history(),
                         ["rainfall_filter", "pressure_normalizer"])
        report.history().clear()
        report.data.clear()
        self.assertEqual(len(report.history()), 2)
        self.assertEqual(len(report), 2)

    def test_five_value_preview(self) -> None:
        report = WeatherReport([float(i) for i in range(7)])
        self.assertEqual(str(report),
                         "WeatherReport: 7 значений [0.0, 1.0, 2.0, 3.0, 4.0]")

    def test_empty_report(self) -> None:
        report = WeatherReport([])
        report(create_rainfall_filter(1.0))
        self.assertEqual(len(report), 0)
        self.assertEqual(report.data, [])
