import numpy as np

matrix = np.array([(1, 2, 3), (4, 5, 6), (7, 8, 9)])
# print(matrix)
# print(matrix[2])
# print(matrix[:, 2])


# i = int(input("i = "))
# j = int(input("j = "))
# swapped = matrix.copy()
# swapped[[i, j]] = swapped[[j, i]]
# print("4.2:\n", swapped)

print(matrix.reshape(-1))
print("4.4:", matrix.flatten())
