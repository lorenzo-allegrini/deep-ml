import numpy as np

def accuracy_score(y_true, y_pred):
    sub = y_true - y_pred
    sub = abs(sub)
    return 1 - (np.sum(sub) / len(sub))
    