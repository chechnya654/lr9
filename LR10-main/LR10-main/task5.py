import numpy as np

a = int(input("a = "))
b = int(input("b = "))
n = int(input("n = "))

arr = np.random.randint(a, b + 1, n)
print(arr)

print(arr[(arr > 4) & (arr % 3 == 0)])

arr2 = arr.copy()
mask = (arr2 >= 4) & (arr2 <= 7)
arr2[mask] = -arr2[mask]
print(arr2)

other = np.random.randint(a, b + 1, n)
print(other)
print(np.sum(arr == other))
