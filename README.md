# Weather CLI

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Консольная утилита для обработки числовых показаний метеостанции. Проект
разработан в рамках лабораторной работы № 10 (вариант `Closure_4`) и
дополнен функциональностью лабораторной работы № 11: логированием,
отладкой и профилированием.

## 1. Вариант и предметная область

**Вариант: Closure_4.** Предметная область — показания метеостанции.
Основной тип данных — `list[float]`. Используются фабрики преобразования
температуры, фильтрации осадков и нормализации давления, декораторы,
`WeatherReport` и `WeatherPipeline`.

## 2. Формат входных данных

Используется TXT: исходные данные представляют собой плоский список чисел,
поэтому достаточно записывать по одному числу в строке. Файл должен быть
в кодировке UTF-8; десятичный разделитель — точка. Пустые строки пропускаются.
Пустой файл допустим и обрабатывается с предупреждением. Текст вместо числа,
`nan` и бесконечность считаются ошибкой формата.

## 3. Структура проекта

```text
weather-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── main.py
├── data/
│   └── input.txt
├── src/weathercli/
│   ├── __init__.py
│   ├── types.py
│   ├── fileio.py
│   ├── logger.py
│   ├── factories/
│   │   ├── __init__.py
│   │   └── transformers.py
│   ├── decorators/
│   │   ├── __init__.py
│   │   └── tools.py
│   ├── analyzers/
│   │   ├── __init__.py
│   │   └── analyzer.py
│   └── pipeline/
│       ├── __init__.py
│       └── processor.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   └── test_stats_mode.py
└── examples/
    └── demo_usage.sh
```

В каждом подпакете есть `__init__.py` с публичным реэкспортом и `__all__`.
Файлы `data/output.txt` и `data/app.log` создаются при запуске и исключены
из Git.

## 4. Требования и установка

Требуется Python 3.10 или новее. Внешние зависимости времени выполнения
отсутствуют. Из корня проекта создайте виртуальное окружение и установите
проект:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -e .
```

Linux / macOS:

```bash
source .venv/bin/activate
python -m pip install -e .
```

## 5. Примеры запуска

Команды выполняются из корня проекта. CLI и тесты поддерживают запуск из
исходного дерева; editable-установка нужна для использования пакета как
установленного модуля.

```bash
# Справка
python main.py --help

# Режим process
python main.py -i data/input.txt -o data/output.txt --min-mm 5 -v

# Режим analyze
python main.py -i data/input.txt -m analyze --reference 760

# Режим stats
python main.py -i data/input.txt -m stats

# Перевод значений из Цельсия в Фаренгейт
python main.py -i data/input.txt --to-fahrenheit

# Несколько преобразований в установленном порядке
python main.py -i data/input.txt --min-mm 5 --reference 760 -v
```

Поддерживаются три режима:

- `process` применяет преобразователи через `WeatherPipeline` и сохраняет
  результат.
- `analyze` применяет преобразователи через `WeatherReport`, выводит
  историю операций и количество значений.
- `stats` применяет преобразователи через `WeatherPipeline` и выводит
  количество, минимум, максимум, среднее и медиану.

Результат каждого режима сохраняется. Порядок преобразований при совместном
указании аргументов: Фаренгейт, фильтр осадков, нормализация давления.
Если специфичные аргументы не заданы, программа предупреждает и возвращает
данные без изменений.

## 6. Пример входного файла

Файл `data/input.txt` содержит по одному числу на строку:

```text
-10.0
0.0
2.5
5.0
10.0
20.0
750.0
760.0
770.0
```

## 7. Аргументы командной строки

| Аргумент | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `--input`, `-i` | `str` | обязателен | Путь к входному TXT-файлу |
| `--output`, `-o` | `str` | `data/output.txt` | Путь для сохранения результата |
| `--mode`, `-m` | `choices` | `process` | Режим: `process`, `analyze` или `stats` |
| `--verbose`, `-v` | флаг | `False` | Включить подробный вывод DEBUG в консоль |
| `--to-fahrenheit` | флаг | `False` | Перевести температуру из Цельсия в Фаренгейт |
| `--min-mm` | `float` | `None` | Оставить значения не ниже порога осадков |
| `--reference` | `float` | `None` | Вычесть эталон из каждого значения давления |
| `--help`, `-h` | флаг | — | Показать справку |

`--min-mm` не может быть отрицательным. Числовые аргументы должны быть
конечными; значение `0` включает соответствующий преобразователь.

Коды завершения: `0` — успех; `1` — ошибка чтения или отсутствующий входной
файл; `2` — ошибка записи или некорректные аргументы CLI; `3` — неверный
формат входных данных.

## 8. Тестирование

Из корня проекта выполните:

```bash
python -m unittest discover tests -v
```

Набор содержит **14 тестов** для фабрик-замыканий, декораторов, анализатора,
конвейера и статистического режима CLI. По результатам последней проверки
все 14 тестов завершились успешно. Ручные проверки CLI и негативных сценариев
приведены в `REPORT.md`.

## 9. Логирование

В приложении используется стандартный модуль Python `logging`. Логи
выводятся в консоль и сохраняются в `data/app.log`; файл открывается в
режиме дозаписи `a` с кодировкой UTF-8. Поддерживаются уровни DEBUG,
INFO, WARNING и ERROR. Без `--verbose` в консоль выводятся INFO и более
важные сообщения; с `--verbose` — DEBUG и более важные сообщения.
Файловый обработчик записывает DEBUG и более важные сообщения.

Запуск:

```powershell
py main.py -i data/input.txt
py main.py -i data/input.txt --verbose
Get-Content data/app.log -Tail 20 -Encoding UTF8
```

## 10. Отладка

Для повторения отладки откройте `bag_dlya_closure_4.py` в Visual Studio
Code, поставьте точки останова в функциях с ошибочной логикой и запустите
файл через Run and Debug (F5). Используйте Step Over (F10), Step Into
(F11) и панели Variables/Watch для проверки аргументов и промежуточных
значений. В учебном скрипте обнаружены и исправлены семь ошибок;
таблица с симптомами, точками наблюдения и исправлениями приведена
в `REPORT.md`.

## 11. Профилирование

Профилирование выполнялось на исправленном проекте с помощью
`cProfile`, `pstats` и `timeit`.

Сохранение профилей и просмотр топ-5 функций:

```powershell
py -m cProfile -o process.prof main.py -i data/input.txt --mode process
py -m cProfile -o analyze.prof main.py -i data/input.txt --mode analyze
py -m cProfile -o stats.prof main.py -i data/input.txt --mode stats
py -c "import pstats; pstats.Stats('stats.prof').strip_dirs().sort_stats('cumulative').print_stats(5)"
```

Примеры измерений отдельных операций через `timeit`:

```powershell
$env:PYTHONPATH="$PWD\src"
py -m timeit -n 1000 -r 3 -s "from weathercli.factories.transformers import create_celsius_to_fahrenheit; data=[-10.0,0.0,2.5,5.0,10.0,15.0,20.0,25.0,30.0]; convert=create_celsius_to_fahrenheit()" "convert(data)"
```

Результаты и сравнение трёх режимов приведены в `REPORT.md`.

## 12. Автор и публикация

Автор: **Зиганшина Алина**.

Группа: **ИТ-3**.

Публичный репозиторий проекта:

[https://github.com/glukozaalina1-cloud/weather-cli](https://github.com/glukozaalina1-cloud/weather-cli)

Основная ветка проекта — `main`. Изменения из веток
`feature/refactoring` и `feature/cli` интегрированы в `main`.
Актуальную историю коммитов можно посмотреть на
[GitHub — commits main](https://github.com/glukozaalina1-cloud/weather-cli/commits/main)
или командами:

```bash
git branch -avv
git log --graph --oneline --decorate --all
```

