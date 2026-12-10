import numpy as np


def digit_network_forward(image, weights, biases):
    """Run an image through a fully connected sigmoid network.

    Returns (output activations rounded to 4 decimals, predicted digit).
    """
    image = np.array(image)
    image = np.reshape(image, (-1,))
    weights = [np.array(weights[i]) for i in range(len(weights))]
    biases = [np.array(biases[i]) for i in range(len(biases))]
    def sigmoid(z):
        return 1 / (1 + np.exp(-z))

    def layer_passthrough(current, weight, bias):
        return sigmoid(weight @ current + bias)
    
    current = image
    for i in range(len(weights)):
        current = layer_passthrough(current, weights[i], biases[i] )


    return (np.round(current, 4).tolist(), np.argmax(current))

