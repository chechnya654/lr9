from datetime import date

s = input()

try:
    date.fromisoformat(s)
    print('yes')
except ValueError:
    print('no')