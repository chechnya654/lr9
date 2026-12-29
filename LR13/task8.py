from datetime import date

year = date.fromisoformat(input()).year

try:
    date(year, 2, 29)
    print('yes')
except ValueError:
    print('No')