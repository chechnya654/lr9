import numpy as np

arr = np.random.randint(0, 10, (2, 3, 4, 5))
print("Форма:", arr.shape)

# Сумма по последним двум осям (2 и 3); результат формы (2, 3)
sums = arr.sum(axis=(2, 3))
print("Суммы по последним двум осям:\n", sums)
