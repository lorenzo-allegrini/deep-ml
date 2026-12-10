import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    A = np.array(A)
    T = np.array(T)
    S = np.array(S)
    try:
        T_inv = np.linalg.inv(T)
        S_inv = np.linalg.inv(S)
    except:
        return -1

    try:
        transformed_matrix = T_inv @ A @ S
        return transformed_matrix
    except:
        return -1