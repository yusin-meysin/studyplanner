"""Модели и базовые данные StudyPlanner."""

from __future__ import annotations

from typing import Any

RECORD_FIELDS = ("course", "task", "due", "status")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"course": "Пример 1", "task": "Пример 1", "due": "2026-12-21", "status": "Пример 1"},
        {"course": "Пример 2", "task": "Пример 2", "due": "2026-12-22", "status": "Пример 2"}
    ]
