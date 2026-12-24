import numpy as np


def k_largest(arr, k):
    return np.sort(arr)[::-1][:k]


example = np.array([2.3, 6.2, -5.3, 1.7, 1.9, 2.4])
print(k_largest(example, 3))  # [6.2 2.4 2.3]

a = float(input("a = "))
b = float(input("b = "))
n = int(input("n = "))
k = int(input("k = "))

arr = np.random.uniform(a, b, n)
print(arr)
print(k_largest(arr, k))
