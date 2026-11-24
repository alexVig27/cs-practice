import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows*columns).reshape(rows, columns).tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    a = np.array(matrix)
    return a[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    a = np.array(matrix).copy()
    a[row_start:row_stop, column_start:column_stop] = value
    return a.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.array(matrix)
    v = np.array(vector)
    return (a @ v).tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    l = np.array(left)
    r = np.array(right)
    return (l @ r).tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    a = np.array(matrix)
    return a.T.tolist()

def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.array(matrix)
    v = np.array(vector)
    res = np.linalg.solve(a, v)
    return res.tolist()

def tensor_channel_mean(tensor: list) -> list:
    t = np.array(tensor)
    return t.mean(axis=1).tolist()

