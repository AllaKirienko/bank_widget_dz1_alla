## Установка

Для установки зависимостей используется Poetry.

Установите зависимости командой:

```bash
poetry install
Для запуска виртуального окружения:

```bash
poetry shell

## Использование

### Фильтрация операций по статусу

Функция `filter_by_state` возвращает список операций с указанным статусом.

Пример:

```python
from src.processing.processing import filter_by_state

filtered_transactions = filter_by_state(transactions)

print(filtered_transactions)

## Тестирование

Для проверки работы функций используются тесты `pytest`.

Запуск всех тестов:

```bash
pytest
pytest --cov=src --cov-report=html

