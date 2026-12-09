import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    values = np.arange(rows * columns)
    table = values.reshape(rows, columns)
    return table.tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    if not matrix:
        return []

    array = np.asarray(matrix, dtype=float)
    fragment = array[row_start:row_stop, column_start:column_stop]
    return fragment.tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    if not matrix:
        return []

    changed = np.asarray(matrix, dtype=float).copy()
    changed[row_start:row_stop, column_start:column_stop] = value
    return changed.tolist()


def matrix_vector_product(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    array = np.asarray(matrix, dtype=float)
    values = np.asarray(vector, dtype=float)
    product = array @ values
    return product.tolist()
