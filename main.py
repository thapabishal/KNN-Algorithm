from distance_calculator import (
    Euclidean_distance,
    Manhattan_distance,
    Minkowski_distance,
)
from index_finding import index_value
from get_nearest_label import nearest_label

if __name__ == "__main__":
    X = [[2, 3], [4, 6], [20, 31], [10, 15]]
    y = [0, 1, 0, 1]
    test_input = [4, 5]
    k = 2

    # Calculating distance in each algorithm
    euclidean_distance = Euclidean_distance(test_input, X)
    manhattan_distance = Manhattan_distance(test_input, X)
    minkowski_distance = Minkowski_distance(test_input, X)

    # Finding the shortest distance (number = k)
    eucl_k_index = index_value(euclidean_distance, k=k)
    man_k_index = index_value(manhattan_distance, k=k)
    mink_k_index = index_value(minkowski_distance, k=k)

    # now checking the index value with label data and predicting nearest label

    eucl_nearest = nearest_label(eucl_k_index, y=y)
    man_nearest = nearest_label(man_k_index, y=y)
    mink_nearest = nearest_label(mink_k_index, y=y)

    print(eucl_nearest[0])
    print(man_nearest[0])
    print(mink_nearest[0])
