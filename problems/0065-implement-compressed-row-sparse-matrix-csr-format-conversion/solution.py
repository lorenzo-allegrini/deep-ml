import numpy as np

def compressed_row_sparse_matrix(dense_matrix):
	"""
	Convert a dense matrix to its Compressed Row Sparse (CSR) representation.

	:param dense_matrix: 2D list representing a dense matrix
	:return: A tuple containing (values array, column indices array, row pointer array)
	"""
	dense_matrix = np.array(dense_matrix)
	vals = []
	col_idx = []
	row_ptr = [0]
	for i in range(dense_matrix.shape[0]):
		for j, k in enumerate(dense_matrix[i, :]):
			if k != 0:
				vals.append(int(k))
				col_idx.append(j)
		row_ptr.append(len(vals))
	

	return vals, col_idx, row_ptr
	pass
