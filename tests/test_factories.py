"""Проверки фабрик погодных преобразователей."""

# Позволяет запускать unittest из корня без предварительной установки пакета.
from pathlib import Path
import sys

_SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))


import unittest

from weathercli.factories import (
    create_celsius_to_fahrenheit, create_pipeline,
    create_pressure_normalizer, create_rainfall_filter,
)


class TestFactories(unittest.TestCase):
    """Замыкания варианта Closure_4."""

    def test_temperature_and_empty_input(self) -> None:
        convert = create_celsius_to_fahrenheit()
        self.assertEqual(convert([-40.0, 0.0, 100.0]), [-40.0, 32.0, 212.0])
        self.assertEqual(convert([]), [])
        self.assertEqual(create_rainfall_filter(5.0)([]), [])
        self.assertEqual(create_pressure_normalizer(760.0)([]), [])

    def test_independent_thresholds_and_references(self) -> None:
        light = create_rainfall_filter(2.0)
        heavy = create_rainfall_filter(5.0)
        data = [0.0, 2.0, 5.0, 10.0]
        self.assertEqual(light(data), [2.0, 5.0, 10.0])
        self.assertEqual(heavy(data), [5.0, 10.0])
        self.assertEqual(light(data), [2.0, 5.0, 10.0])
        normal = create_pressure_normalizer(760.0)
        other = create_pressure_normalizer(750.0)
        self.assertEqual(normal([750.0, 760.0]), [-10.0, 0.0])
        self.assertEqual(other([750.0, 760.0]), [0.0, 10.0])
        self.assertEqual(normal([760.0]), [0.0])

    def test_pipeline_left_to_right(self) -> None:
        pipeline = create_pipeline([
            create_pressure_normalizer(5.0), create_rainfall_filter(3.0),
        ])
        self.assertEqual(pipeline([5.0, 8.0, 10.0]), [3.0, 5.0])
        self.assertEqual(create_pipeline([])([1.0]), [1.0])
