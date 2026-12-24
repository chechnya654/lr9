import csv

FILE_NAME = "numbers.csv"

total = 0

with open(FILE_NAME, encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    for number, row in enumerate(reader, start=1):
        numbers = [float(value) for value in row]
        row_sum = sum(numbers)
        total += row_sum
        print(f"Строка {number}: {', '.join(row)}  ->  сумма = {row_sum}")

print("-" * 40)
print(f"Общий итог: {total}")
