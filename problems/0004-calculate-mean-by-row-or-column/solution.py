import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
	matrix = np.array(matrix)
	means = []
	if mode == 'row':
		for i in range(matrix.shape[0]):
			means.append(np.mean(matrix[i, :]))
	else:
		for i in range(matrix.shape[1]):
			means.append(np.mean(matrix[:, i]))


	return means