import numpy as np
import random

m1 = np.random.randint(0, 100, (12, 12))
print("1)")
print(m1)

m2 = np.random.rand(3, 3, 2)
print("2)")
print(m2)

m3 = np.zeros((6, 6), dtype=int)
m3[1:-1, 1:-1] = 1
print("3)")
print(m3)

m4 = np.diag([1, 2, 3, 4], k=1)
print("4)")
print(m4)

m5 = np.tile(np.array([[0, 1], [1, 0]]), (4, 4))
print("5)")
print(m5)
