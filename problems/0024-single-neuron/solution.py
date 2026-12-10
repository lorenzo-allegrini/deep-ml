import math
import numpy as np
def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    probabilities = []

    def sigmoid(z):
        return 1 / (1 + math.exp(-z))
    for row in features:
        r_sum = bias
        for x, w in zip(row, weights):
            r_sum += x * w

        probabilities.append(sigmoid(r_sum))

    def ms_func(pred, label):
        errors = [(pred[i] - label[i])**2 for i in range(len(pred))]
        return np.mean(errors)
    mse = ms_func(probabilities, labels)
    return probabilities, mse