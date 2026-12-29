from datetime import time

t1 = time.fromisoformat(input())
t2 = time.fromisoformat(input())

s1 = t1.hour * 3600 + t1.minute * 60 + t1.second
s2 = t2.hour * 3600 + t2.minute * 60 + t2.second

if s2 >= s1:
    print(s2 - s1)
else:
    print(s1 - s2)
