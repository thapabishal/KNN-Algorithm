import numpy as np
def index_value(distances,k =2):
    sorted_index = np.argsort(distances)
    return sorted_index [:k]