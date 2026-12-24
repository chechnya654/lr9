import numpy as np

a = float(input())
b = float(input())
n = int(input())

arr = np.random.uniform(a,b,n)
print(arr)

print(arr.max(), arr.min())

arr2 = arr.copy()
arr2[np.argmax(arr2)] = -1
print(arr2)

print(np.sort(arr)[::-1])
