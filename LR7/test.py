x = [[i, i * 10] for i in range(1, 6 + 1)]
x = [x for pair in x for x in pair]
print(x)