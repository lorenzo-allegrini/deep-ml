import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    
    if len(vectors) == 1:
        return [1]
    vectors = np.array(vectors)
    cov = np.cov(vectors)
    return cov