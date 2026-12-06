# Weather CLI

Консольная обработка показаний метеостанции: преобразование данных и анализ отчёта.
Лабораторная работа № 10 на основе требований ЛР 8.

## Вариант

**Closure_4 — обработка погодных данных.** Тип данных — `list[float]`.
Реализованы четыре фабрики, три декоратора, `WeatherReport` и `WeatherPipeline`.

## Выбор формата

TXT выбран, потому что данные — плоский список чисел, по одному числу на строку.

## Структура проекта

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

`data/output.txt` и `data/app.log` создаются при запуске и исключены из Git.

## Установка

Python 3.10 или новее. Внешних зависимостей времени выполнения нет.
В корне проекта выполнить:

```bash
python -m pip install -e .
```

После установки пакет импортируется из корня проекта:

```bash
python -c "from weathercli.factories import create_rainfall_filter"
```

## Запуск

Команды выполняются из корня проекта.

```bash
python main.py --help
python main.py -i data/input.txt --to-fahrenheit -v
python main.py -i data/input.txt --min-mm 5
python main.py -i data/input.txt -m analyze --reference 760
python main.py -i data/input.txt --min-mm 750 --reference 760 -v
python main.py -i data/input.txt -o data/output/all.txt
```

`process` применяет преобразователи через `WeatherPipeline` и сохраняет TXT.
`analyze` применяет их через `WeatherReport`, выводит историю и количество
значений, затем сохраняет TXT. Без преобразователей выводится предупреждение
и сохраняются исходные числовые данные.

При совместном указании параметров порядок такой:
перевод в Фаренгейт, фильтр осадков, нормализация давления.
Все операции применяются к одному списку чисел, как в варианте ЛР 8.

## Входной файл

UTF-8, по одному числу на строку. Дробная часть отделяется точкой:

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

Пустые строки пропускаются. Пустой файл обрабатывается с предупреждением.
Текст вместо числа, `nan` и бесконечности считаются неверным форматом.
Результат записывается в таком же формате.

## Аргументы CLI

| Аргумент | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `--input`, `-i` | str | обязательный | Входной TXT |
| `--output`, `-o` | str | `data/output.txt` | Выходной TXT |
| `--mode`, `-m` | choices | `process` | `process` или `analyze` |
| `--verbose`, `-v` | флаг | False | Промежуточные результаты |
| `--to-fahrenheit` | флаг | False | Перевод по формуле F = C × 9/5 + 32 |
| `--min-mm` | float | None | Оставить значения не ниже порога осадков |
| `--reference` | float | None | Вычесть эталон из каждого значения давления |
| `--help`, `-h` | флаг | — | Справка |

`--min-mm` не может быть отрицательным. Числовые аргументы должны быть конечными.
Значение `0` включает соответствующий преобразователь.

Коды выхода: `0` — успех, `1` — ошибка чтения, `2` — ошибка записи
или аргументов CLI, `3` — неверный формат данных.

## Тесты

```bash
python -m unittest discover tests -v
```

12 дымовых тестов проверяют все четыре части ЛР 8.
Проверка CLI, негативных сценариев и журнала — в `REPORT.md`.

## Автор и публикация

Автор: Зиганшина Алина.
Группа: ИТ-3.
Ссылка на публичный репозиторий: https://github.com/glukozaalina1-cloud/weather-cli.

Архив содержит `.git` с коммитами и двумя слитыми ветками `feature/*`.
После распаковки заполнить ФИО, группу и ссылку выше, создать пустой публичный
репозиторий `weather-cli` на GitHub и выполнить команды, подставив свои данные:

```bash
git config user.name "Имя Фамилия"
git config user.email "your-email@example.com"
git add README.md
git commit -m "docs: add author details and public repository link"
git remote add origin https://github.com/USERNAME/weather-cli.git
git push -u origin main
git push origin feature/refactoring feature/cli
git log --graph --oneline --all
```

На занятии показать `--help`, оба режима, специфичные аргументы и два ошибочных запуска.
