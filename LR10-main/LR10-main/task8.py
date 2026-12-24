import numpy as np

a = float(input("a = "))
b = float(input("b = "))
N = int(input("N = "))
M = int(input("M = "))

# 8.1 A (NxM), B (MxK): число столбцов A равно числу строк B
A = np.random.uniform(a, b, (N, M))
K = 3  # размер выбран самостоятельно
B = np.random.uniform(a, b, (M, K))
print("A:\n", A)
print("B:\n", B)
print("8.1 Произведение A @ B:\n", A @ B)

# 8.2 Квадратные матрицы n x n: диагональ произведения
n = N
C = np.random.uniform(a, b, (n, n))
D = np.random.uniform(a, b, (n, n))
print("8.2 Диагональ C @ D:", np.diag(C @ D))
