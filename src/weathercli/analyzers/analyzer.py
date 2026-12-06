"""Отчёт о погоде с историей преобразований."""

from weathercli.types import Transformer, WeatherData


class WeatherReport:
    """Хранит числовые данные и историю применённых преобразователей."""

    def __init__(self, data: WeatherData) -> None:
        self._data = list(data)
        self._history: list[str] = []

    def __call__(self, transformer: Transformer) -> "WeatherReport":
        """Изменяет текущий отчёт и дополняет историю."""
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        return f"WeatherReport: {len(self)} значений {self._data[:5]}"

    @property
    def data(self) -> WeatherData:
        """Возвращает копию текущих данных."""
        return self._data.copy()

    def history(self) -> list[str]:
        """Возвращает копию истории операций."""
        return self._history.copy()
