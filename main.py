"""Консольная обработка показаний метеостанции, Closure_4."""

import argparse
import logging
import math
import statistics
from pathlib import Path
import sys

# Поддержка запуска из исходного дерева без предварительной установки пакета.
_SRC_DIR = Path(__file__).resolve().parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from weathercli import WeatherPipeline, WeatherReport, __version__
from weathercli.decorators import log_calls
from weathercli.factories import (
    create_celsius_to_fahrenheit,
    create_pressure_normalizer,
    create_rainfall_filter,
)
from weathercli.fileio import load_data, save_data
from weathercli.logger import setup_logging
from weathercli.types import Transformer, WeatherData

logger = logging.getLogger("weathercli")

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Разбирает и проверяет параметры запуска."""
    parser = argparse.ArgumentParser(
        description="Weather CLI: обработка данных метеостанции (Closure_4)",
        epilog=(
            "Примеры:\n"
            "  python main.py -i data/input.txt --to-fahrenheit -v\n"
            "  python main.py -i data/input.txt --min-mm 5\n"
            "  python main.py -i data/input.txt -m analyze --reference 760"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--input", "-i", type=str, required=True,
        help="путь к TXT-файлу: по одному числу на строку",
    )
    parser.add_argument(
        "--output", "-o", type=str, default="data/output.txt",
        help="путь результата (по умолчанию data/output.txt)",
    )
    parser.add_argument(
        "--mode", "-m", choices=("process", "analyze", "stats"),
        default="process", help="режим: process, analyze или stats",
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="включить подробные сообщения DEBUG в консоль",
    )
    parser.add_argument(
        "--to-fahrenheit", action="store_true",
        help="перевести температуры из Цельсия в Фаренгейт",
    )
    parser.add_argument(
        "--min-mm", type=float, default=None,
        help="минимальное количество осадков в миллиметрах",
    )
    parser.add_argument(
        "--reference", type=float, default=None,
        help="эталон для нормализации давления",
    )

    args = parser.parse_args(argv)

    for name in ("min_mm", "reference"):
        value = getattr(args, name)
        if value is not None and not math.isfinite(value):
            parser.error(f"--{name.replace('_', '-')} должно быть конечным")

    if args.min_mm is not None and args.min_mm < 0:
        parser.error("--min-mm должно быть >= 0")

    return args

def build_transformers(args: argparse.Namespace) -> list[Transformer]:
    """Собирает преобразователи из фабрик ЛР 8."""
    transformers = []

    if args.to_fahrenheit:
        transformers.append(create_celsius_to_fahrenheit())

    if args.min_mm is not None:
        transformers.append(create_rainfall_filter(args.min_mm))

    if args.reference is not None:
        transformers.append(create_pressure_normalizer(args.reference))

    logger.info("Подготовлено преобразователей: %s", len(transformers))

    if not transformers:
        logger.warning(
            "Преобразователи не заданы: данные возвращаются без изменений"
        )

    return transformers

def log_step(name: str, size: int) -> None:
    """Записывает результат шага конвейера в журнал."""
    logger.info("Применён преобразователь %s; значений: %s", name, size)

def mode_process(data: WeatherData, args: argparse.Namespace) -> WeatherData:
    """Запускает метеорологический конвейер."""
    pipeline = WeatherPipeline(
        build_transformers(args),
        verbose=args.verbose,
        on_step=log_step,
    )
    return pipeline.process(data)

def mode_analyze(data: WeatherData, args: argparse.Namespace) -> WeatherData:
    """Применяет преобразователи через WeatherReport и выводит историю."""
    report = WeatherReport(data)

    for transformer in build_transformers(args):
        applied = log_calls(transformer)
        report(applied)
        log_step(transformer.__name__, len(report))

    logger.info("%s", report)
    logger.info("История: %s", report.history())
    logger.info("Количество значений: %s", len(report))

    return report.data

def mode_stats(data: WeatherData, args: argparse.Namespace) -> WeatherData:
    """Обрабатывает данные и выводит основные статистические показатели."""
    pipeline = WeatherPipeline(
        build_transformers(args),
        verbose=args.verbose,
        on_step=log_step,
    )
    result = pipeline.process(data)

    if not result:
        logger.warning("Статистика не рассчитана: нет данных")
        return result

    logger.info("Статистика:")
    logger.info("Количество значений: %s", len(result))
    logger.info("Минимум: %s", min(result))
    logger.info("Максимум: %s", max(result))
    logger.info("Среднее: %s", statistics.mean(result))
    logger.info("Медиана: %s", statistics.median(result))
    return result


def fail(message: str, code: int) -> int:
    """Сообщает об ошибке и возвращает установленный код выхода."""
    logger.error(message)
    logger.info("Завершение с кодом %s", code)
    return code

def main(argv: list[str] | None = None) -> int:
    """Связывает CLI, чтение, обработку и запись результата."""
    args = parse_args(argv)

    setup_logging(Path("data/app.log"), args.verbose)

    logger.info("Запуск Weather CLI %s", __version__)
    logger.info("Аргументы: %s", vars(args))

    input_path = Path(args.input)
    output_path = Path(args.output)

    try:
        data = load_data(input_path)
    except (ValueError, UnicodeError) as error:
        return fail(f"Неверный формат файла {input_path}: {error}", 3)
    except OSError as error:
        return fail(f"Не удалось прочитать {input_path}: {error}", 1)

    logger.info("Загружен файл %s; значений: %s", input_path, len(data))

    if not data:
        logger.warning("Входные данные пусты")

    handler = {"process": mode_process, "analyze": mode_analyze, "stats": mode_stats}[args.mode]
    result = handler(data, args)

    try:
        save_data(output_path, result)
    except OSError as error:
        return fail(f"Не удалось записать {output_path}: {error}", 2)

    logger.info(
        "Сохранено значений: %s. Файл: %s",
        len(result),
        output_path,
    )
    logger.info("Завершение с кодом 0")
    return 0

if __name__ == "__main__":
    sys.exit(main())