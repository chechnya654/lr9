from datetime import date, timedelta

d = date.fromisoformat(input())
n = int(input())

print(d + timedelta(days=n))