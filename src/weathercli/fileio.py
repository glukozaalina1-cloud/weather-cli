"""Чтение чисел из TXT и сохранение результата."""

import math
from pathlib import Path

from weathercli.types import WeatherData

def load_data(path: Path) -> WeatherData:
    """Читает по одному конечному числу из каждой непустой строки."""
    data = []

    for number, line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
        if not line.strip():
            continue

        try:
            value = float(line.strip())
        except ValueError as error:
            raise ValueError(f"Строка {number}: ожидается число") from error

        if not math.isfinite(value):
            raise ValueError(f"Строка {number}: число должно быть конечным")

        data.append(value)

    return data

def save_data(path: Path, data: WeatherData) -> None:
    """Создаёт папки результата и записывает числа в UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(f"{value}\n" for value in data),
        encoding="utf-8",
    )