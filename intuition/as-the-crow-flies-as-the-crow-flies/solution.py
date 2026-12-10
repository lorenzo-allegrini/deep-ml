import numpy as np
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    dist = 0
    for _ in range(len(a)):
        dist += ((a[_] - b[_])**2)

    return np.sqrt(dist)
    
