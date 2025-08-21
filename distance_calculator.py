import numpy as np
def Euclidean_distance(test_input, X):
    distances = list()
    for i in X:
        distance = ((test_input[0] - i[0])**2 + (test_input[1] - i[1])**2)**0.5
        distances.append(distance)
    return distances
    
def Manhattan_distance(test_input, X):
    distances = list()
    for i in X:
        distance = np.abs(test_input[0] - i[0])+ np.abs(test_input[1] - i[1])
        distances.append(distance)
    return distances

def Minkowski_distance(test_input, X, p=3):
    distances = list()
    for i in X:
        distance = (np.abs(test_input[0] - i[0]))**p + (np.abs(test_input[1] - i[1]))**p
        distance = distance**(1/p)
        distances.append(distance)
    return distances
