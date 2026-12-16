
def bukvi(stroka):
    schet = {}
    for simvol in stroka.lower():
        if simvol.isalpha():
            schet[simvol] = schet.get(simvol, 0) + 1
    return schet



def func(s,d):
    if bukvi(s) == bukvi(d):
        return True
    else:
        return False

print(func(input(), input()))
