import csv
import json

CSV_FILE = "data-861-15-12-2026.csv"
JSON_FILE = "data.json"
CSV_BACK_FILE = "data_back.csv"

#CSV -> JSON
with open(CSV_FILE, encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file, delimiter=";")
    next(reader)
    rows = []
    for row in reader:
        rows.append(row)

with open(JSON_FILE, "w", encoding="utf-8") as file:
    json.dump(rows, file, ensure_ascii=False, indent=4)

print(f"CSV -> JSON: {len(rows)} записей: {JSON_FILE}")

#JSON -> CSV
with open(JSON_FILE, encoding="utf-8") as file:
    data = json.load(file)

field_names = list(data[0].keys())

with open(CSV_BACK_FILE, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=field_names, delimiter=";")
    writer.writeheader()
    writer.writerows(data)

print(f"JSON -> CSV: {len(data)} записей: {CSV_BACK_FILE}")
