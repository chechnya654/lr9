sotr = {}
kurs = {}

def func1():
    allp=[]
    for x in sotr:
        allp.append(x)
    for x in kurs:
        allp.append(x)
    return set(allp)

print(func1())

def func2():
    odn = []
    for x in kurs:
        if x in sotr:
            odn.append(x)

    return odn

print(func2())

def func3():
    tol = []
    for x in kurs:
        if x not in sotr:
            tol.append(x)

    return tol

print(func3())

def func4():
    neodn = []
    for x in kurs:
        if x not in sotr:
            neodn.append(x)

    for x in sotr:
        if x not in kurs:
            neodn.append(x)

    return set(neodn)

print(func4())
