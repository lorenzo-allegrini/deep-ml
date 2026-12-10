import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    trace = matrix[0][0] + matrix[1][1]
    det_a = np.linalg.det(matrix)
    char_eq = [1,- trace, + det_a]
    
    return sorted(np.roots(char_eq), reverse = True)