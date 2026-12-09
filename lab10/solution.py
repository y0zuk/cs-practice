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


def matrix_multiply(
    left: list[list[float]], right: list[list[float]]
) -> list[list[float]]:
    left_array = np.asarray(left, dtype=float)
    right_array = np.asarray(right, dtype=float)
    product = left_array @ right_array
    return product.tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    array = np.asarray(matrix, dtype=float)
    return array.T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    array = np.asarray(matrix, dtype=float)
    values = np.asarray(vector, dtype=float)
    solution = np.linalg.solve(array, values)
    return np.round(solution, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    array = np.asarray(tensor, dtype=float)
    if not tensor:
        return []

    channel_mean = array.mean(axis=-1)
    return channel_mean.tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    first_point = np.asarray(first, dtype=float)
    second_point = np.asarray(second, dtype=float)
    difference = first_point - second_point
    distance = np.linalg.norm(difference)
    return round(float(distance), 6)
