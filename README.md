# Лабораторная работа № 1 — Инструменты контроля качества и CI

Технологии и методы программирования. Группа 6213, вариант 21 (исходный проект по информационной безопасности).

## Исходный проект

[Pull request № 336](https://github.com/itsecd/isb-2026/pull/336/files), ветка `kapystapro:lab3`, директория `lab_3`. Проект реализует генерацию RSA-ключей, RSA-OAEP с SHA-256 для симметричного ключа и ChaCha20 для файлов. Сохранены пять модулей, четыре режима CLI и формат файлов. Исходные ключи и бинарные результаты намеренно не перенесены.

[Задание](https://github.com/itsecd/prog-instruments-labs/tree/main/lab_1).

## Установка

Проект рассчитан на отдельный публичный репозиторий. Требуются Python 3.12, Git, GNU Make; Pyright также использует Node.js (может загрузить его автоматически при наличии сети).

Linux / macOS / Git Bash (Windows: путь активации `.venv/Scripts/activate` вместо `.venv/bin/activate`):

```bash
python -m venv .venv
source .venv/bin/activate
make install
make format
make fulltest
```

В PowerShell активировать окружение можно командой `.\.venv\Scripts\Activate.ps1`. Если Make недоступен, установите GNU Make либо выполните соответствующие команды из таблицы напрямую.

## Команды Makefile

| Команда | Действие | Прямая команда |
| --- | --- | --- |
| `make install` | Установка зависимостей | `python -m pip install -r requirements-dev.txt` |
| `make run` | Справка CLI | `python main.py --help` |
| `make lint` | Статический анализ | `python -m ruff check .` |
| `make format` | Автоформатирование | `python -m ruff format .` |
| `make format-check` | Проверка форматирования | `python -m ruff format --check .` |
| `make typecheck` | Проверка типов | `python -m pyright` |
| `make fullcheck` | Все статические проверки | Три проверки выше без автоформатирования |
| `make test` | Модульные тесты | `python -m unittest discover -s tests -v` |
| `make fulltest` | Статические проверки и тесты | `make fullcheck test` |
| `make precommit` | Установка обоих Git hooks | `python -m pre_commit install --hook-type pre-commit --hook-type pre-push` |

## Инструменты контроля качества

Ruff настроен в `pyproject.toml`: правила E (стиль), F (ошибки Pyflakes), I (порядок импортов), UP (современный синтаксис), B (типичные ошибки flake8-bugbear). Длина строки — 88, кавычки — двойные.

Pyright использует `pyrightconfig.json` с режимом `standard`. Исправлены потенциально некорректные типы возвращаемых ключей, добавлена проверка типа RSA, аннотации JSON через TypedDict и валидация полей. Удалены неиспользуемые импорты, упорядочены импорты, упрощена обработка аргументов CLI. Ошибки файловых операций теперь передаются вызывающему коду, а не скрываются. Недопустимый режим CLI отклоняется argparse.

## Git hooks

В корне Git-репозитория, после установки зависимостей:

```bash
git init
make precommit
python -m pre_commit run --all-files
python -m pre_commit run --all-files --hook-stage pre-push
```

Если репозиторий уже существует, `git init` не требуется. Pre-commit проверяет стиль и формат, pre-push выполняет полный набор проверок и тестов. При работе из терминала активируйте `.venv` перед commit/push. Для локальных хуков используются установленные в проекте инструменты.

## Демонстрация программы

```bash
python main.py -m 4 -i data/example.txt -o data/encrypted.bin
python main.py -m 3 -i data/encrypted.bin -o data/decrypted.bin
```

Проверка совпадения исходного и восстановленного файлов:

```bash
python -c "from pathlib import Path; print(Path('data/example.txt').read_bytes() == Path('data/decrypted.bin').read_bytes())"
```

Режимы: 1 — генерация ключей, 2 — шифрование, 3 — дешифрование, 4 — генерация и шифрование. Ключи и бинарные результаты исключены из Git через `.gitignore`. Учебная реализация ChaCha20 без аутентификации не предназначена для защиты реальных секретов.

## GitHub Actions

`.github/workflows/ci.yml` запускает Ruff, проверку форматирования, Pyright и тесты при pull request и push в main. Для сдачи нужно загрузить проект в отдельный репозиторий, открыть PR, проверить вкладку Actions и сохранить скриншот успешного запуска. Workflow подготовлен, но удалённый запуск не проверялся.

## Фактическая проверка

В среде подготовки выполнены 8 тестов unittest (все успешно), компиляция Python-модулей и проверка CLI. Ruff, Pyright и pre-commit не удалось установить в этой среде: пакеты недоступны. Перед сдачей обязательно выполнить `make format`, `make fulltest` и проверить оба хука; нулевое число замечаний не подтверждено.
