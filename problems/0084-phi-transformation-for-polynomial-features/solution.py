import numpy as np

def phi_transform(data: list[float], degree: int) -> list[list[float]]:
	"""
	Perform a Phi Transformation to map input features into a higher-dimensional space by generating polynomial features.

	Args:
		data (list[float]): A list of numerical values to transform.
		degree (int): The degree of the polynomial expansion.

	"""
	# Your code here
	data = np.array(data)
	ans =[]
	if degree < 0:
		return []
	for i in data:
		val_i = []
		for j in range(degree+1):
			val_i.append(i**j)


		ans.append(val_i)

	return ans
	pass

