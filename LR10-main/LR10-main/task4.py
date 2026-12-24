import numpy as np

a = int(input("a = "))
b = int(input("b = "))
N = int(input("N = "))
M = int(input("M = "))

arr = np.random.randint(a, b, (N, M))
print("Исходный массив:\n", arr)

print("1)")
print(arr - arr.mean(axis=1, keepdims=True))

i = int(input("i = "))
j = int(input("j = "))
swapped = arr.copy()
swapped[[i, j]] = swapped[[j, i]]
print("2)")
print(swapped)
print("3)")
print(arr.reshape(M, N))
print("4)")
print(arr.reshape(-1))
