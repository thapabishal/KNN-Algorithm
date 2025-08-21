from collections import Counter

def nearest_label(nearest_label, y):
    labels = [y[i] for i in nearest_label]
    counter = Counter(labels).most_common(1)[0]
    return counter