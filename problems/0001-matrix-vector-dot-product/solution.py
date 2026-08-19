def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
	# Return a list where each element is the dot product of a row of 'a' with 'b'.
	# If the number of columns in 'a' does not match the length of 'b', return -1.
	import numpy as np
	a = np.array(a)
	if (a.shape)[1] == len(b):
		ans = []
		for i in range(len(a)):
			dot_prod = np.sum(a[i, :] * b)
			ans.append(dot_prod)
		return ans

	else:
		return(-1)
	

	pass