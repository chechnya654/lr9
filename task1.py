def func(d):
    s=d.replace(" ","")
    s=s.lower()
    alp=[]
    for x in range(len(s)):
        if s[x] not in alp:
            alp.append(s[x])
    return alp, len(alp)
print(func(input()))