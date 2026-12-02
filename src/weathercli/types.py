"""Типы числовых данных метеостанции."""

from collections.abc import Callable

WeatherData = list[float]
Transformer = Callable[[WeatherData], WeatherData]
