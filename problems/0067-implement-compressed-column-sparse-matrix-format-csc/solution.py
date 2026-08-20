import numpy as np
def compressed_col_sparse_matrix(dense_matrix):
	"""
	Convert a dense matrix into its Compressed Column Sparse (CSC) representation.

	:param dense_matrix: List of lists representing the dense matrix
	:return: Tuple of (values, row indices, column pointer)
	"""
	dense_matrix = np.array(dense_matrix)
	vals = []
	row_idx = []
	col_ptr = [0]
	for i in range(dense_matrix.shape[1]):
		for j,k in enumerate(dense_matrix[:, i]):
			if k != 0:
				vals.append(int(k))
				row_idx.append(j)
		col_ptr.append(len(vals))
	return vals, row_idx, col_ptr
