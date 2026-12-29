def numbers(x, k1, k2):
    x1 = x[k2:]
    x2 = x[:k1]
    x_res = x1 + x[k1:k2] + x2
    return x_res


k1 = int(input())
k2 = int(input())
x = 1
x = [x + i for i in range(8)]
print(x)
print(numbers(x, k1, k2))
