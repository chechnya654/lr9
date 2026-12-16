def func(d):
    d=d.lower()
    s=d.split()
    sl1=set(s[0])
    sl2=set(s[1])
    sl3=set(s[2])


    if sl1 == sl2 and sl1 == sl3:
        return True
    else:
        return False


print(func(input()))