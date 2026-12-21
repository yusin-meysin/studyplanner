def format_table(records: list) -> str:
    """Сформирует текстовую таблицу из списка записей.

    Все значения в каждой колонке выравниваются по ширине,
    определяемой максимальной длиной среди всех ячеек этой колонки
    (с учётом заголовков). Записи — это последовательности, элементы
    которых преобразуются в строки.

    Параметры
    ---------
    records:
        Список записей. Каждая запись — последовательность (tuple/list).
        Список может быть пустым.

    Возвращает
    ---------
    str
        Строка, представляющая таблицу.

    Пример
    -------
    >>> format_table([("Курс", "Дедлайн")], [("Python", "31.12")])
    'Курс  Дедлайн\\nPython 31.12'
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")

    if not records:
        return ""

    for record in records:
        if not isinstance(record, (tuple, list)):
            raise TypeError("каждая запись должна быть последовательностью")

    headers = [str(record[0]) for record in records]
    rows = [[str(cell) for cell in record[1:]] for record in records]

    columns = list(zip(*([headers] + rows)))
    widths = [max(len(str(cell)) for cell in column) for column in columns]

    def render_row(cells: list) -> str:
        return "  ".join(cell.ljust(widths[i]) for i, cell in enumerate(cells))

    lines = [render_row(headers)]
    lines.extend(render_row(row) for row in rows)
    return "\n".join(lines)
