"""Модели и базовые данные StudyPlanner."""

from __future__ import annotations

from pathlib import Path
from typing import Any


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
