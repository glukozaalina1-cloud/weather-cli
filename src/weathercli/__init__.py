"""Weather CLI: обработка данных метеостанции, Closure_4."""

from .analyzers import WeatherReport
from .pipeline import WeatherPipeline

__version__ = "1.0.0"
__all__ = ["WeatherReport", "WeatherPipeline", "__version__"]
