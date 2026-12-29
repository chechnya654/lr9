def gen(n):
    x = [i*11 for i in range(1, n+1)]
    return x


def opening(lst):
    x = [x for pair in lst for x in pair]
    return x
    
    
def opening2(n):
    x = [[i, i * 10] for i in range(1, n + 1)]
    print(x)
    x = [x for pair in x for x in pair]
    return x
    

def last(lst2):
    x = [x**2 if x % 2 == 0 else x + 2 for x in lst2]   
    print(x)
    return x

lst = [[1, 10], [2, 20], [3, 30], [4, 40]]
lst2 = list(range(1, 21))


print(gen(int(input())))
print(opening(lst))
print(opening2(int(input())))
print(last(lst2))