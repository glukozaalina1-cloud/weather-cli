"""Фабрики преобразователей варианта Closure_4."""

from collections.abc import Iterable

from weathercli.types import Transformer, WeatherData


def create_celsius_to_fahrenheit() -> Transformer:
    """Создаёт преобразователь температур: F = C * 9 / 5 + 32."""
    def celsius_to_fahrenheit(data: WeatherData) -> WeatherData:
        return [value * 9 / 5 + 32 for value in data]
    return celsius_to_fahrenheit


def create_rainfall_filter(min_mm: float) -> Transformer:
    """Оставляет значения осадков не ниже min_mm миллиметров."""
    def rainfall_filter(data: WeatherData) -> WeatherData:
        return [value for value in data if value >= min_mm]
    return rainfall_filter


def create_pressure_normalizer(reference: float) -> Transformer:
    """Вычитает эталонное давление reference из каждого значения."""
    def pressure_normalizer(data: WeatherData) -> WeatherData:
        return [value - reference for value in data]
    return pressure_normalizer


def create_pipeline(transformers: Iterable[Transformer]) -> Transformer:
    """Создаёт замыкание, применяющее преобразователи слева направо."""
    saved_transformers = tuple(transformers)

    def pipeline(data: WeatherData) -> WeatherData:
        current = data
        for transformer in saved_transformers:
            current = transformer(current)
        return current
    return pipeline
