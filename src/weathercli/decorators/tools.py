"""Декораторы логирования, подсчёта и повторения вызовов."""

import logging
from collections.abc import Callable
from functools import wraps
from typing import Any

logger = logging.getLogger("weathercli")

def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Записывает имя функции, аргументы и результат."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug("Вызов '%s': %s, %s", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logger.debug("Результат: %s", result)
        return result

    return wrapper

def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Считает вызовы в атрибуте call_count."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper

def retry(times: int = 3) -> Callable:
    """Выполняет не более times попыток и пробрасывает последнюю ошибку."""
    if times < 1:
        raise ValueError("Число попыток должно быть положительным")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise

        return wrapper

    return decorator