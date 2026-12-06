# Отчёт по лабораторной работе № 10

Вариант: **Closure_4**, показания метеостанции. Данные: `list[float]`. TXT выбран для плоского списка чисел.

Таблица аргументов CLI и команды запуска приведены в README.md.

## Тесты

```text
python -m unittest discover tests -v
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
Ran 12 tests in 0.001s

OK
```

## Проверка CLI

Оба режима с `--min-mm 750 --reference 760 -v` вернули `[-10.0, 0.0, 10.0]`. В analyze выведены история и размер.

Перевод `[-40, 0, 100]` в Фаренгейт дал `[-40.0, 32.0, 212.0]`. Проверены совместное применение всех преобразователей, нулевые параметры, отсутствие преобразователей и создание папок.

Отрицательный порог осадков, nan/inf в аргументах и неизвестный режим дают код 2 без трейсбека.

## Негативные сценарии

Проверено в Linux. Временный каталог заменён на `<tmp>`. Для проверки прав выполнены `chmod 000 unreadable.txt` и `chmod 500 protected`; после проверки права восстановлены.

| Сценарий | Код выхода |
| --- | --- |
| Нет файла | 1 |
| Путь — папка | 1 |
| Неверный формат | 3 |
| Неконечное число | 3 |
| Пустой файл | 0 |
| Нет прав на чтение | 1 |
| Нет прав на запись | 2 |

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

## Пример data/app.log

```text
[2026-12-02 14:35:39] [INFO] Запуск Weather CLI 1.0.0
[2026-12-02 14:35:39] [INFO] Аргументы: {'input': 'data/input.txt', 'output': 'data/output.txt', 'mode': 'process', 'verbose': True, 'to_fahrenheit': False, 'min_mm': 750.0, 'reference': 760.0}
[2026-12-02 14:35:39] [INFO] Загружен файл data/input.txt; значений: 9
[2026-12-02 14:35:39] [INFO] Подготовлено преобразователей: 2
[2026-12-02 14:35:39] [INFO] Применён преобразователь rainfall_filter; значений: 3
[2026-12-02 14:35:39] [INFO] Применён преобразователь pressure_normalizer; значений: 3
[2026-12-02 14:35:39] [INFO] Сохранён файл data/output.txt; значений: 3
[2026-12-02 14:35:39] [INFO] Завершение с кодом 0
```

Режим дозаписи проверен: следующий запуск сохранил предыдущие записи.

## История Git

В истории проекта присутствуют осмысленные коммиты, две feature-ветки и два слияния через `git merge --no-ff`.

```text
* b97e941 (HEAD -> main, origin/main, origin/HEAD) docs: refresh report Git history
* 9ef24ed docs: update latest main commit reference
* 5c2b66a docs: update project documentation
*   65329f7 Merge remote-tracking branch 'origin/main'
|\\
| *   0ebde70 merge: integrate remote documentation updates
| |\\
| | * e5ee4a3 Update REPORT.md
| | * 0682378 Update REPORT.md
| | * 517abea Update README.md
| | * b88ea0b Update REPORT.md
| | * 826eb7c Update README.md
* | | 258c878 fix: align package imports and source-tree execution
* | |   ef81252 merge: integrate remote documentation updates
|\\ \\ \\
| |/ /
|/| |
| * | 69ba139 docs: improve README examples
| * | 36c19c5 docs: expand lab report details
| * | 9fb8562 Update README.md
| * | 3cb1e98 docs: add lab report documentation
| |/
* / 96f383f docs: finalize lab documentation
|/
* c063c54 docs: add usage reference and verification report
* a73cd4f refactor: align weather interface with PEP 8
*   6a5eda2 feat: merge command line interface and file handling
|\\
| * 43e80e2 (origin/feature/cli) chore: add sample readings and CLI demonstration commands
| * 08ea80e feat: add process and analyze CLI modes with error exit codes
| * 108bfd2 feat: add validated TXT input and append-only application log
|/
*   8be26fd refactor: merge modular weather implementation
|\\
| * 843ef44 (origin/feature/refactoring) test: add smoke tests for all four Closure_4 components
| * 6cb3976 refactor: organize Closure_4 components into modular package
|/
* e353898 chore: initialize project with gitignore and license
```

## Публикация

Публичный репозиторий проекта:

[https://github.com/glukozaalina1-cloud/weather-cli](https://github.com/glukozaalina1-cloud/weather-cli)

Основная ветка проекта — `main`. Актуальная версия опубликована на GitHub. В истории Git присутствуют ветки `feature/refactoring` и `feature/cli`, изменения из которых интегрированы в `main` посредством `git merge`.

Актуальный указатель на последний коммит основной ветки всегда доступен на GitHub: https://github.com/glukozaalina1-cloud/weather-cli/commits/main. Приведённый выше вывод Git — снимок истории на момент проверки.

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
Ran 12 tests in 0.004s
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

Все 12 автоматических тестов пройдены; базовый запуск, справка, режим analyze и запуск с аргументом преобразования температуры завершились без ошибок.
