# Отчёт по лабораторной работе № 10

Вариант: **Closure_4**, показания метеостанции. Данные: `list[float]`. TXT выбран для плоского списка чисел.

Таблица аргументов CLI и команды запуска приведены в README.md.

## Тесты

Команда:

```text
python -m unittest discover tests -v
```

Результат проверки в чистом клоне:

```text
test_empty_report (test_analyzers.TestWeatherReport.test_empty_report) ... ok
test_five_value_preview (test_analyzers.TestWeatherReport.test_five_value_preview) ... ok
test_mutation_and_history (test_analyzers.TestWeatherReport.test_mutation_and_history) ... ok
test_independent_counters (test_decorators.TestDecorators.test_independent_counters) ... ok
test_log_and_metadata (test_decorators.TestDecorators.test_log_and_metadata) ... ok
test_retry_success_and_last_error (test_decorators.TestDecorators.test_retry_success_and_last_error) ... ok
test_independent_thresholds_and_references (test_factories.TestFactories.test_independent_thresholds_and_references) ... ok
test_pipeline_left_to_right (test_factories.TestFactories.test_pipeline_left_to_right) ... ok
test_temperature_and_empty_input (test_factories.TestFactories.test_temperature_and_empty_input) ... ok
test_empty_pipeline (test_pipeline.TestWeatherPipeline.test_empty_pipeline) ... ok
test_processing_steps_and_iteration (test_pipeline.TestWeatherPipeline.test_processing_steps_and_iteration) ... ok
test_quiet_mode_still_logs_steps (test_pipeline.TestWeatherPipeline.test_quiet_mode_still_logs_steps) ... ok

----------------------------------------------------------------------
Ran 12 tests

OK
```

## Проверка установки и импорта

В Windows PowerShell из корня проекта выполнена команда:

```powershell
py -m pip install -e .
```

Результат: пакет `weather-cli 1.0.0` успешно собран и установлен в editable-режиме.

После установки проверен импорт публичного API пакета из корня проекта:

```powershell
python -c "from weathercli.factories import create_pipeline; print('IMPORT OK')"
```

Результат:

```text
IMPORT OK
```

## Проверка CLI

Поддерживаются два режима из трёх предложенных в задании: `process` и `analyze`. Этого достаточно для требования о реализации минимум двух режимов.

Оба режима с `--min-mm 750 --reference 760 -v` вернули `[-10.0, 0.0, 10.0]`. В режиме `analyze` выведены история и размер.

Перевод `[-40, 0, 100]` в Фаренгейт дал `[-40.0, 32.0, 212.0]`. Проверены совместное применение всех преобразователей, нулевые параметры, отсутствие преобразователей и создание папок.

Отрицательный порог осадков, `nan/inf` в аргументах и неизвестный режим дают код 2 без трейсбека.

## Негативные сценарии

Ранее негативные сценарии проверены в Linux. Временный каталог заменён на `<tmp>`. Для проверки прав выполнены `chmod 000 unreadable.txt` и `chmod 500 protected`; после проверки права восстановлены.

| Сценарий | Код выхода |
| --- | --- |
| Нет файла | 1 |
| Путь — папка | 1 |
| Неверный формат | 3 |
| Неконечное число | 3 |
| Пустой файл | 0 |
| Нет прав на чтение | 1 |
| Нет прав на запись | 2 |

Примеры сообщений при проверке:

```text
Нет файла
python main.py -i <tmp>/missing.txt
Ошибка: Не удалось прочитать <tmp>/missing.txt: [Errno 2] No such file or directory: '<tmp>/missing.txt'
Код выхода: 1

Путь — папка
python main.py -i <tmp>
Ошибка: Не удалось прочитать <tmp>: [Errno 21] Is a directory: '<tmp>'
Код выхода: 1

Неверный формат
python main.py -i <tmp>/broken.txt
Ошибка: Неверный формат файла <tmp>/broken.txt: Строка 1: ожидается число
Код выхода: 3

Неконечное число
python main.py -i <tmp>/infinite.txt
Ошибка: Неверный формат файла <tmp>/infinite.txt: Строка 1: число должно быть конечным
Код выхода: 3

Пустой файл
python main.py -i <tmp>/empty.txt -o <tmp>/nested/output.txt
Предупреждение: входные данные пусты
Предупреждение: Преобразователи не заданы: данные возвращаются без изменений
Сохранено значений: 0. Файл: <tmp>/nested/output.txt
Код выхода: 0

Нет прав на чтение
python main.py -i <tmp>/unreadable.txt
Ошибка: Не удалось прочитать <tmp>/unreadable.txt: [Errno 13] Permission denied: '<tmp>/unreadable.txt'
Код выхода: 1

Нет прав на запись
python main.py -i data/input.txt -o <tmp>/protected/output.txt
Предупреждение: Преобразователи не заданы: данные возвращаются без изменений
Ошибка: Не удалось записать <tmp>/protected/output.txt: [Errno 13] Permission denied: '<tmp>/protected/output.txt'
Код выхода: 2
```

Дополнительно в Windows PowerShell 6 декабря проверены:
- отсутствующий входной файл: понятное сообщение, код 1;
- путь к каталогу вместо файла: ошибка чтения, код 1 (Windows вернула `Permission denied` для каталога);
- недоступный путь для выходного файла (`Z:\\test\\output.txt`): понятное сообщение, код 2.

## Пример data/app.log

Журнал дописывается в файл в UTF-8. Проверено, что записи сохраняются при последующих запусках. Пример ниже получен при проверке в Windows PowerShell 6 декабря:

```text
[2026-12-06 19:08:08] [INFO] Запуск Weather CLI 1.0.0
[2026-12-06 19:08:08] [INFO] Аргументы: {'input': 'data/input.txt', 'output': 'data/output.txt', 'mode': 'process', 'verbose': True, 'to_fahrenheit': False, 'min_mm': 5.0, 'reference': None}
[2026-12-06 19:08:08] [INFO] Загружен файл data\\input.txt; значений: 9
[2026-12-06 19:08:08] [INFO] Подготовлено преобразователей: 1
[2026-12-06 19:08:08] [INFO] Применён преобразователь rainfall_filter; значений: 6
[2026-12-06 19:08:08] [INFO] Сохранён файл data\\output.txt; значений: 6
[2026-12-06 19:08:08] [INFO] Завершение с кодом 0
[2026-12-06 19:09:10] [INFO] Запуск Weather CLI 1.0.0
[2026-12-06 19:09:10] [INFO] Аргументы: {'input': 'data/input.txt', 'output': 'Z:\\test\\output.txt', 'mode': 'process', 'verbose': False, 'to_fahrenheit': False, 'min_mm': None, 'reference': None}
[2026-12-06 19:09:10] [INFO] Загружен файл data\\input.txt; значений: 9
[2026-12-06 19:09:10] [INFO] Подготовлено преобразователей: 0
[2026-12-06 19:09:10] [WARNING] Преобразователи не заданы: данные возвращаются без изменений
[2026-12-06 19:09:10] [ERROR] Не удалось записать Z:\\test\\output.txt: [WinError 3] Системе не удается найти указанный путь: 'Z:\\'
[2026-12-06 19:09:10] [INFO] Завершение с кодом 2
```

Проверены уровни `INFO`, `WARNING`, `ERROR`, временная метка, запуск с версией, запись аргументов, загрузка данных и их объёма, число подготовленных преобразователей, каждый применённый преобразователь и количество значений после него, сохранение, ошибки и завершение с кодом возврата.

## История Git

История проверена по актуальному удалённому репозиторию GitHub (ветка `main`). Ниже приведены последние коммиты основной ветки до текущего обновления этого отчёта:

```text
1f500fa docs: update report with Windows verification results
adcc3c0 docs: correct git graph formatting
1e6a77f docs: link current main branch history
809efd5 docs: update report with clean clone verification
b97e941 docs: refresh report Git history
9ef24ed docs: update latest main commit reference
5c2b66a docs: update project documentation
65329f7 Merge remote-tracking branch 'origin/main'
258c878 fix: align package imports and source-tree execution
ef81252 merge: integrate remote documentation updates
69ba139 docs: improve README examples
36c19c5 docs: expand lab report details
9fb8562 Update README.md
3cb1e98 docs: add lab report documentation
2c77452 docs: add README usage instructions
0ebde70 merge: integrate remote documentation updates
e5ee4a3 Update REPORT.md
96f383f docs: finalize lab documentation
0682378 Update REPORT.md
517abea Update README.md
b88ea0b Update REPORT.md
826eb7c Update README.md
c063c54 docs: add usage reference and verification report
a73cd4f refactor: align weather interface with PEP 8
6a5eda2 feat: merge command line interface and file handling
8be26fd refactor: merge modular weather implementation
43e80e2 chore: add sample readings and CLI demonstration commands
e353898 chore: initialize project with gitignore and license
843ef44 test: add smoke tests for all four Closure_4 components
08ea80e feat: add process and analyze CLI modes with error exit codes
6cb3976 refactor: organize Closure_4 components into modular package
108bfd2 feat: add validated TXT input and append-only application log
```

В истории подтверждены две рабочие ветки:
- `feature/refactoring` — коммиты `6cb3976` и `843ef44`; изменения вошли в `main` через merge-коммит `8be26fd`.
- `feature/cli` — коммиты `108bfd2`, `08ea80e` и `43e80e2`; изменения вошли в `main` через merge-коммит `6a5eda2`.

Далее работа продолжалась в `main`; также в истории есть merge-коммиты `ef81252`, `0ebde70` и `65329f7`. Сравнение обеих feature-веток с `main` показывает, что у них нет уникальных коммитов, отсутствующих в основной ветке (`ahead_by = 0`).

В истории остались несколько ранних сообщений `Update README.md` и `Update REPORT.md`, а также merge-сообщения. Это не мешает работе Git и не влияет на код, но не все старые сообщения оформлены по Conventional Commits. Историю не переписывали, чтобы сохранить последовательность разработки.

Для просмотра полной актуальной истории непосредственно в Git можно выполнить:

```bash
git branch -avv
git log --graph --oneline --decorate --all
```

После публикации этого обновления отчёта появится новый коммит с самим обновлением документации; поэтому команды выше показывают наиболее актуальную историю без необходимости вручную поддерживать в отчёте изменяющуюся строку `HEAD`.

## Публикация

Публичный репозиторий проекта:

[https://github.com/glukozaalina1-cloud/weather-cli](https://github.com/glukozaalina1-cloud/weather-cli)

Основная ветка проекта — `main`. В истории Git присутствуют ветки `feature/refactoring` и `feature/cli`, изменения из которых интегрированы в `main` посредством `git merge`.

Актуальный указатель на последний коммит основной ветки доступен на GitHub: https://github.com/glukozaalina1-cloud/weather-cli/commits/main. Приведённый выше вывод Git — снимок истории на момент проверки и не обновляется автоматически.

Для просмотра истории разработки можно выполнить:

```bash
git branch -avv
git log --graph --oneline --all
```

## Финальная проверка чистого клона

Проверка выполнена в отдельной папке после клонирования публичного репозитория. Использовался Python 3.11.9; установка сторонних runtime-зависимостей не потребовалась.

Команды и результаты:

```text
python main.py -i data/input.txt
Предупреждение: Преобразователи не заданы: данные возвращаются без изменений
Сохранено значений: 9. Файл: data\\output.txt

python -m unittest discover tests -v
Ran 12 tests
OK

python main.py --help
Справка CLI отображена корректно; все аргументы и примеры запуска присутствуют.

python main.py -i data/input.txt -m analyze --reference 760
WeatherReport: 9 значений [-770.0, -760.0, -757.5, -755.0, -750.0]
История: ['pressure_normalizer']
Количество значений: 9
Сохранено значений: 9. Файл: data\\output.txt

python main.py -i data/input.txt --to-fahrenheit
Сохранено значений: 9. Файл: data\\output.txt
```

Все 12 автоматических тестов пройдены; базовый запуск, справка, режим `analyze` и запуск с аргументом преобразования температуры завершились без ошибок. Дополнительно подтверждены editable-установка и импорт публичного API пакета.


## Этап 1. Логирование

Для централизованного логирования создан модуль `src/weathercli/logger.py`
с функцией `setup_logging(log_file, verbose)`.

- Логгер `weathercli` настроен на уровень DEBUG.
- Консольный обработчик выводит INFO и более важные сообщения в обычном режиме;
  при флаге `--verbose` его уровень переключается на DEBUG.
- Файловый обработчик записывает DEBUG и более важные сообщения в
  `data/app.log`.
- Файл открывается в режиме дозаписи `a` с кодировкой UTF-8.
- Формат записи: `[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение`.
- В коде используются уровни DEBUG, INFO, WARNING и ERROR.
- Декоратор `log_calls` и конвейер записывают диагностические сообщения через
  стандартный модуль `logging`; вызовов `print()` в `src/` нет.

Работа проверена запуском с `--verbose`, обычным запуском без флага и
просмотром последних записей `data/app.log`. Журнал сохраняет сообщения
между запусками.

## Этап 2. Отладка программы (Debugging)

Для поиска ошибок использовался встроенный отладчик Visual Studio Code. Были установлены точки останова (breakpoints), применялась пошаговая отладка с помощью команды Step Over (F10), а также выполнялся просмотр значений переменных в разделе Variables.

В файле `bag_dlya_closure_4.py` были обнаружены и исправлены 7 ошибок.

| № | Место ошибки | Проявление | Исправление |
|---|---|---|---|
| 1 | Конвертация Цельсия в Фаренгейт | Использовалось вычитание 32 вместо сложения. | `- 32` заменено на `+ 32`. |
| 2 | Фильтр осадков | Условие `mm == min_mm` выбирало только значения, равные порогу. | `==` заменено на `>=`. |
| 3 | Нормализация давления | Вместо вычитания эталонного давления выполнялось сложение. | `p + reference` заменено на `p - reference`. |
| 4 | Функция `create_pipeline` | Сортировка преобразователей нарушала заданный порядок выполнения. | Сортировка заменена на `list(transformers)`. |
| 5 | Метод `WeatherReport.__init__` | Отчёт использовал исходный список без создания копии. | `self._data = data` заменено на `self._data = list(data)`. |
| 6 | Метод `WeatherReport.__call__` | Результат преобразования не сохранялся в данных отчёта. | Добавлено `self._data = transformer(self._data)`. |
| 7 | Метод `WeatherPipeline.process` | Конвейер использовал исходный список без создания копии. | `current = data` заменено на `current = list(data)`. |

### Результаты проверки

После исправления ошибок скрипт `bag_dlya_closure_4.py` был запущен повторно.

Все 7 тестов показали ожидаемые результаты:
- Конвертация температуры выполнена правильно: `[32.0, 212.0]`.
- Фильтр осадков выбрал 2 записи.
- Нормализация давления вернула `[0.0, -10.0]`.
- Порядок преобразований сохранён.
- Данные отчёта не зависят от изменений внешнего списка.
- Метод `__call__` обновляет данные и историю преобразований.
- Конвейер не изменяет исходный список.

**Вывод:** с помощью отладчика Visual Studio Code были найдены и исправлены 7 ошибок. Повторный запуск скрипта подтвердил правильность исправлений.


## 3. Профилирование производительности

Для анализа производительности использовались инструменты `cProfile`, `pstats` и `timeit`.

### 3.1. Анализ с помощью cProfile

Профилирование выполнялось для режимов `process` и `analyze`.

**Результаты режима process:**
- Общее количество вызовов функций: 22 743.
- Общее время выполнения: 0,141 секунды.
- В топ-5 по накопленному времени вошли:
  1. `builtins.exec` — 0,141 с.
  2. `main.py` — 0,141 с.
  3. `_find_and_load` — 0,113 с.
  4. `_find_and_load_unlocked` — 0,112 с.
  5. `_load_unlocked` — 0,099 с.

**Результаты режима analyze:**
- Общее количество вызовов функций: 23 153.
- Общее время выполнения: 0,120 секунды.
- В топ-5 по накопленному времени вошли:
  1. `builtins.exec` — 0,120 с.
  2. `main.py` — 0,120 с.
  3. `_find_and_load` — 0,098 с.
  4. `_find_and_load_unlocked` — 0,097 с.
  5. `_load_unlocked` — 0,085 с.

В обоих режимах значительная часть времени приходится на запуск программы и импорт модулей Python.

### 3.2. Сравнение режимов

| Показатель | process | analyze |
|---|---:|---:|
| Вызовы функций | 22 743 | 23 153 |
| Время выполнения | 0,141 с | 0,120 с |

В проведённом измерении режим `analyze` выполнился немного быстрее. Разница небольшая, поэтому по одному запуску нельзя делать вывод о постоянном превосходстве одного режима.

После первичного профилирования в CLI добавлен третий режим `stats`. Он использует `WeatherPipeline` и выводит количество значений, минимум, максимум, среднее и медиану.

**Результаты режима stats (измерение 13.12.2026):**
- Общее количество вызовов функций: 29 343 (28 655 примитивных вызовов).
- Общее время выполнения: 0,117 секунды.
- В топ-5 по накопленному времени вошли:
  1. `builtins.exec` — 0,117 с.
  2. `main.py` — 0,117 с.
  3. `_find_and_load` — 0,098 с.
  4. `_find_and_load_unlocked` — 0,097 с.
  5. `_load_unlocked` — 0,087 с.

Профиль сохранён в `stats.prof`. Как и в режимах `process` и `analyze`, в топе преобладают запуск приложения и импорт модулей Python.

### 3.3. Измерение времени с помощью timeit

Дополнительно использовался модуль `timeit`:

- Запуск CLI в режиме `process` через отдельный процесс Python: лучший результат — 322 мс.
- Создание объекта `WeatherReport` и получение количества значений: 510 нс.
- Выполнение преобразования температуры: 4,15 мкс.

Измерения отдельных операций позволяют оценить время выполнения конкретных частей программы, а измерение CLI включает дополнительные затраты на запуск Python и импорт модулей.

### 3.4. Вывод и рекомендация по оптимизации

Профилирование показало, что заметную часть времени выполнения занимают запуск приложения и импорт модулей. Для небольшого объёма входных данных программа работает быстро. Полученные результаты позволяют определить основные затраты времени и использовать их для дальнейшей оптимизации.

**Рекомендация:** если время холодного запуска станет значимым, можно перенести импорты редко используемых компонентов внутрь соответствующих режимов CLI (ленивая загрузка). Это уменьшит первоначальные затраты на импорт модулей. После изменения следует повторить `cProfile` и сравнить результаты до и после оптимизации.