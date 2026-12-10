import math

def sigmoid(z: float) -> float:
    #Your code here
    val = 1 / (1 + math.exp(-z))
    return round(val, 4)