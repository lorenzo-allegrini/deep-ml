import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
	#Write your code here and return a python list after reshaping by using numpy's tolist() method

	a = np.array(a)
	if np.prod(a.shape) == np.prod(new_shape):
		a = a.reshape(new_shape)
		reshaped_matrix = a.tolist()
	else:
		reshaped_matrix = []
	
		

	return reshaped_matrix