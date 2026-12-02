"""Декораторы логирования, подсчёта и повторения вызовов."""

from collections.abc import Callable
from functools import wraps
from typing import Any


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Выводит имя функции, аргументы и результат."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"[LOG] Вызов '{func.__name__}': {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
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
                    # По условию retry повторяет любые ошибки функции.
                    if attempt == times - 1:
                        raise
        return wrapper
    return decorator
