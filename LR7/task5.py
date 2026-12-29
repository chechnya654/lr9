import random

def lst(n):
    x = [random.randint(0, 10) for _ in range(n)]
    print(x)
    return min(x), x.index(min(x)), max(x), x.index(max(x)), len(x), [x.count(i) for i in x]
    

print(lst(int(input())))