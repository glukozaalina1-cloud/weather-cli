"""Последовательный конвейер обработки погодных данных."""

from collections.abc import Callable, Iterable, Iterator

from ..types import Transformer, WeatherData


class WeatherPipeline:
    """Применяет преобразователи, выводит шаги и уведомляет журнал."""

    def __init__(
        self,
        transformers: Iterable[Transformer],
        verbose: bool = True,
        on_step: Callable[[str, int], None] | None = None,
    ) -> None:
        self._transformers = list(transformers)
        self._verbose = verbose
        self._on_step = on_step

    def process(self, data: WeatherData) -> WeatherData:
        """Возвращает результат последовательного применения преобразователей."""
        current = data
        for transformer in self._transformers:
            current = transformer(current)
            if self._verbose:
                print(f"[STEP] {transformer.__name__}: {current}")
            if self._on_step is not None:
                self._on_step(transformer.__name__, len(current))
        return current

    def __len__(self) -> int:
        return len(self._transformers)

    def __iter__(self) -> Iterator[Transformer]:
        return iter(self._transformers)
