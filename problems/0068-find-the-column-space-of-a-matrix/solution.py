import numpy as np

def matrix_image(A):
    A = np.asarray(A, dtype=float)
    if A.size == 0:
        return A

    rank = np.linalg.matrix_rank(A)
    selected = []

    for j in range(A.shape[1]):
        if len(selected) == rank:
            break

        candidate = selected + [j]
        if np.linalg.matrix_rank(A[:, candidate]) > len(selected):
            selected.append(j)

    return A[:, selected]


