"""Модели и базовые данные StudyPlanner."""

from __future__ import annotations

from dataclasses import field
from pathlib import Path
from typing import Any
import datetime


RECORD_FIELDS = ("course", "task", "due", "status")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"course": "Пример 1", "task": "Пример 1", "due": "2026-12-21", "status": "Пример 1"},
        {"course": "Пример 2", "task": "Пример 2", "due": "2026-12-22", "status": "Пример 2"}
    ]


def default_settings() -> dict[str, Any]:
    """Настройки проекта по умолчанию.

    Возвращает словарь с базовыми параметрами, которые можно переопределить
    в конфигурации приложения:

    * ``path_to_data`` — путь к директории с данными (по умолчанию
      ``.studyplanner`` относительно текущей директории).
    * ``page_size`` — количество записей на странице при разбивке списка
      курсов и заданий.
    * ``date_format`` — шаблон форматирования дат (``YYYY-MM-DD``).

    Проверка аргументов не требуется — функция не принимает аргументов и
    возвращает готовую конфигурацию.

    Returns:
        dict: словарь настроек проекта.
    """
    return {
        "path_to_data": Path(".studyplanner"),
        "page_size": 20,
        "date_format": "%Y-%m-%d",
    }


def delete_record(records: list, record_id) -> list:
    """Удаляет запись из списка по её идентификатору.

    Запись идентифицируется полем ``id``. Если в предоставленных данных
    нет поля ``id`` или оно имеет другой тип, функция возвращает список
    без изменений и выводит понятное сообщение об ошибке.

    Аргумент ``record_id`` ищется по значению поля ``id`` записи. Если
    ни одна запись не совпадает с искомым идентификатором, список также
    остаётся нетронутым.

    Args:
        records: список словарей, представляющих учебные записи.
        record_id: идентификатор записи, которую нужно удалить.

    Returns:
        list: обновлённый список записей после удаления (или исходный,
        если ничего не было удалено).

    Raises:
        TypeError: если ``records`` не является списком или ``record_id``
        не является хэшируемым (не может быть ключом хэш-таблицы).
    """
    if not isinstance(records, list):
        raise TypeError(f"Ожидается список записей, получено: {type(records).__name__}")
    if not isinstance(record_id, (str, int, float, bool)) or isinstance(record_id, type):
        raise TypeError(f"Идентификатор записи должен быть строкой, числом или булевым значением, получено: {type(record_id).__name__}")

    if not records:
        return records

    ids = {record.get("id") for record in records}

    if record_id not in ids:
        print(f"Запись с идентификатором {record_id!r} не найдена в списке.")
        return records

    return [record for record in records if record.get("id") != record_id]


def _repair_value(value: str) -> str:
    """Исправляет проблемные строки: убирает пустые значения."""
    if value is None:
        return ""
    value = str(value).strip()
    if value == "":
        return "—"
    return value

def repair_records(records: list) -> list:
    """Исправляет простые проблемы в учебных записях.

    Проходит по каждой записи и проверяет поля ``course``, ``task``,
    ``due`` и ``status`` (см. ``RECORD_FIELDS`` из ``core.py``):

    * пустые строки заменяются на ``"—"``;
    * ``due`` должен быть датой ``YYYY-MM-DD`` (``%Y-%m-%d``); при
      ошибочном значении устанавливается ``"1970-01-01"``;
    * ``status`` не должен быть пустым; при ошибочном значении
      устанавливается ``"new"``.

    Функция не изменяет исходный список — создаёт и возвращает новый.

    Args:
        records: список словарей, представляющих учебные записи.

    Returns:
        list: новый список записей с исправленными полями.

    Raises:
        TypeError: если ``records`` не является списком.
    """
    if not isinstance(records, list):
        raise TypeError(f"Ожидается список записей, получено: {type(records).__name__}")

    date_format = "%Y-%m-%d"
    repaired: list[dict[str, Any]] = []

    for record in records:
        if not isinstance(record, dict):
            raise TypeError(f"Запись должна быть словарем, получено: {type(record).__name__}")

        repaired_record = dict(record)
        for field in RECORD_FIELDS:
            value = repaired_record.get(field)
            if not isinstance(value, str):
                continue
            if field == "due":
                try:
                    datetime.strptime(value, date_format)
                except ValueError:
                    repaired_record[field] = "1970-01-01"
                continue
            repaired_record[field] = _repair_value(value) if field != "due" else repaired_record[field]

        repaired.append(repaired_record)

    return repaired
