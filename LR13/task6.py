from datetime import date

d1 = date.fromisoformat(input())
d2 = date.fromisoformat(input())

if d1 < d2:
    print('первая')
elif d1 > d2:
    print('вторая')
else:
    print('равны')