"""StudyPlanner: План учёбы: курсы, задания и сроки."""

from __future__ import annotations

VERSION = "0.1.0"


def main() -> None:
    """Точка входа StudyPlanner."""
    print(f"StudyPlanner {VERSION}")


def _describe_changes(changes: dict) -> str:
    """Формирует строку описания изменений в формате 'ключ: значение'."""
    if not changes:
        return "нет изменений"

    parts = []
    for key, value in changes.items():
        parts.append(f"{key}: {value}")
    return "; ".join(parts)

def dry_run_preview(changes: dict) -> str:
    """Показывает, какие изменения произойдут, без применения их к данным.

    Аргумент:
        changes: словарь, описывающий ожидаемые изменения. Ключи — имена
            сущностей или полей (например, курсов или заданий), значения —
            новые данные, которые будут применены.

    Возвращает:
        строка-описание изменений на русском языке. Если изменений нет,
        возвращается текст «нет изменений».

    Пример:
        >>> dry_run_preview({"course": "Python", "task": "Упражнение 3"})
        'course: Python; task: Упражнение 3'
    """
    if changes is None:
        return "нет изменений"

    if not isinstance(changes, dict):
        raise TypeError(
            f"changes должен быть dict, а не {type(changes).__name__}"
        )

    if not changes:
        return "нет изменений"

    return _describe_changes(changes)


if __name__ == "__main__":
    main()
