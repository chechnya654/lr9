import numpy as np


def nearest_value(arr, x):
    distances = np.abs(arr - x)
    return arr[np.argmax(np.isclose(distances, distances.min()))]


example = np.array([2.3, 6.2, -5.3, 1.7, 1.9, 2.4])
print(nearest_value(example, 1.8))  # 1.7

a = float(input("a = "))
b = float(input("b = "))
n = int(input("n = "))
x = float(input("Число x = "))

arr = np.random.uniform(a, b, n)
print(arr)
print(nearest_value(arr, x))
print(arr)
