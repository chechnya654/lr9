def sort(x):
    x = x.split()
    print(x)
    a = x.copy()
    b = x.copy()
    a.sort(key=len)
    b.sort(key=len, reverse=True)
    return '***'.join(a), '+++'.join(b)

print(sort(input()))