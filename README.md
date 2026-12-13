# Weather CLI

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Консольная утилита для обработки числовых показаний метеостанции. Проект
выполнен в рамках лабораторной работы № 10 на основе лабораторной работы № 8.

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
│   └── test_pipeline.py
└── examples/
    └── demo_usage.sh
```

В каждом подпакете есть `__init__.py` с публичным реэкспортом и `__all__`.
Файлы `data/output.txt` и `data/app.log` создаются при запуске и исключены
из Git.

## 4. Требования и установка

Требуется Python 3.10 или новее. Внешние зависимости времени выполнения
отсутствуют. Из корня проекта создайте виртуальное окружение (необязательно,
но рекомендуется) и установите проект:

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

Команды выполняются из корня проекта. Скрипт CLI и тесты поддерживают запуск из исходного дерева; editable-установка нужна для использования пакета как установленного модуля:

```bash
# Справка
python main.py --help

# Режим process: фильтрация осадков и подробный вывод
python main.py -i data/input.txt -o data/output/rain.txt --min-mm 5 -v

# Режим analyze: нормализация относительно заданного давления
python main.py -i data/input.txt -m analyze --reference 760

# Перевод значений из Цельсия в Фаренгейт
python main.py -i data/input.txt --to-fahrenheit

# Несколько преобразований в установленном порядке
python main.py -i data/input.txt --min-mm 5 --reference 760 -v
```

Поддерживаются три режима. `process` применяет преобразователи через
`WeatherPipeline` и сохраняет результат. `analyze` применяет их через
`WeatherReport`, выводит историю операций и количество значений. `stats`
применяет преобразователи через `WeatherPipeline` и выводит количество,
минимум, максимум, среднее и медиану. Результат каждого режима сохраняется. Порядок преобразований при совместном
указании аргументов: Фаренгейт, фильтр осадков, нормализация давления.
Преобразования применяются к одному списку чисел в соответствии с логикой
фабрик исходной ЛР № 8.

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
| `--verbose`, `-v` | флаг | `False` | Включить подробные сообщения DEBUG |
| `--to-fahrenheit` | флаг | `False` | Перевести температуру из Цельсия в Фаренгейт |
| `--min-mm` | `float` | `None` | Оставить значения не ниже порога осадков |
| `--reference` | `float` | `None` | Вычесть эталон из каждого значения давления |
| `--help`, `-h` | флаг | — | Показать справку |

`--min-mm` не может быть отрицательным. Числовые аргументы должны быть
конечными; значение `0` включает соответствующий преобразователь.

Коды завершения: `0` — успех; `1` — ошибка чтения или отсутствующий входной
файл; `2` — ошибка записи или некорректные аргументы CLI; `3` — неверный формат
входных данных.

## 8. Тестирование

Из корня проекта выполните (предварительная установка пакета не требуется):

```bash
python -m unittest discover tests -v
```

Набор содержит 14 тестов для фабрик-замыканий, декораторов, анализатора,
конвейера и статистического режима CLI. Ручные проверки CLI и негативных сценариев приведены в `REPORT.md`.

## 9. Журнал и отчёт

Журнал работы дописывается в `data/app.log`. Строки содержат временную метку,
уровень (`DEBUG`, `INFO`, `WARNING`, `ERROR`) и сообщение. В `REPORT.md` приведены
результаты тестов, проверки CLI, негативные сценарии с кодами выхода, пример
журнала и граф истории Git.

## 10. Автор и публикация

Автор: **Зиганшина Алина**.

Группа: **ИТ-3**.

Публичный репозиторий проекта:

[https://github.com/glukozaalina1-cloud/weather-cli](https://github.com/glukozaalina1-cloud/weather-cli)

Основная ветка проекта — `main`. Актуальная версия опубликована на GitHub. В истории Git присутствуют ветки `feature/refactoring` и `feature/cli`, изменения из которых интегрированы в `main` посредством `git merge`.

Актуальный последний коммит основной ветки можно посмотреть в [истории main на GitHub](https://github.com/glukozaalina1-cloud/weather-cli/commits/main).

Для просмотра истории разработки можно выполнить:

```bash
git branch -avv
git log --graph --oneline --all
```

## Логирование (Logging)

В приложении используется стандартный модуль Python `logging`.

- Логи выводятся в консоль и сохраняются в файл `data/app.log`.
- Каждая запись содержит дату, время и уровень важности.
- Поддерживаются уровни DEBUG, INFO, WARNING и ERROR.
- Параметр `--verbose` включает подробные сообщения DEBUG в консоли.
- Новые записи добавляются в конец файла журнала.

## Отладка (Debugging)

Отладка проекта выполнялась с помощью отладчика Visual Studio Code.

- Использовались точки останова (Breakpoints).
- Команды Step Over и Step Into применялись для пошагового выполнения программы.
- Проверялись значения переменных.
- В предоставленном скрипте Closure_4 были найдены и исправлены семь ошибок.

## Профилирование (Profiling)

Для анализа производительности использовались инструменты `cProfile`, `pstats` и `timeit`.

- `cProfile` применяется для сбора статистики выполнения режимов `process`, `analyze` и `stats`.
- `pstats` использовался для вывода пяти функций с наибольшим накопленным временем выполнения.
- `timeit` применялся для измерения времени выполнения отдельных операций и запуска CLI.

Для профилирования всех режимов используйте команды ниже:

```powershell
py -m cProfile -s cumulative main.py --input data/input.txt --mode process
py -m cProfile -s cumulative main.py --input data/input.txt --mode analyze
py -m cProfile -s cumulative main.py --input data/input.txt --mode stats
py -m timeit -n 5 -r 3 -s "import subprocess,sys" "subprocess.run([sys.executable,'main.py','--input','data/input.txt','--mode','stats'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)"
```

Для сохранения профиля используйте `py -m cProfile -o stats.prof main.py --input data/input.txt --mode stats`, затем выведите топ функций командой `py -c "import pstats; pstats.Stats('stats.prof').strip_dirs().sort_stats('cumulative').print_stats(5)"`.