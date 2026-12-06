"""Проверки WeatherPipeline."""

# Позволяет запускать unittest из корня без предварительной установки пакета.
from pathlib import Path
import sys

_SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))


from contextlib import redirect_stdout
from io import StringIO
import unittest

from weathercli.factories import (
    create_pressure_normalizer, create_rainfall_filter,
)
from weathercli.pipeline import WeatherPipeline


class TestWeatherPipeline(unittest.TestCase):
    """Порядок, итерация и логирование преобразований."""

    def test_processing_steps_and_iteration(self) -> None:
        transformers = [create_pressure_normalizer(5.0),
                        create_rainfall_filter(3.0)]
        pipeline = WeatherPipeline(transformers)
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(pipeline.process([5.0, 8.0, 10.0]), [3.0, 5.0])
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(list(pipeline), transformers)
        self.assertIn("pressure_normalizer", output.getvalue())
        self.assertIn("rainfall_filter", output.getvalue())

    def test_empty_pipeline(self) -> None:
        self.assertEqual(WeatherPipeline([]).process([1.0]), [1.0])
        self.assertEqual(WeatherPipeline([]).process([]), [])

    def test_quiet_mode_still_logs_steps(self) -> None:
        steps = []
        pipeline = WeatherPipeline(
            [create_rainfall_filter(3.0)], verbose=False,
            on_step=lambda name, size: steps.append((name, size)),
        )
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(pipeline.process([1.0, 5.0]), [5.0])
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(steps, [("rainfall_filter", 1)])
