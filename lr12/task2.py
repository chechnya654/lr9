import csv

FILE_NAME = "data-861-15-12-2026.csv"
ROWS_TO_SHOW = 10

#csv.reader
print("csv.reader")
with open(FILE_NAME, encoding="utf-8", newline="") as file:
    reader = csv.reader(file, delimiter=";")
    english_header = next(reader)   # 1-я строка: названия колонок латиницей
    russian_header = next(reader)   # 2-я строка: названия колонок по-русски

    for i, row in enumerate(reader):
        if ROWS_TO_SHOW is not None and i >= ROWS_TO_SHOW:
            break
        print(f"Запись {i + 1}")
        # Выводим первые 13 колонок (последние — служебные геоданные)
        for title, value in list(zip(russian_header, row))[:13]:
            print(f"  {title}: {value if value else '—'}")
        print("-" * 50)

#csv.DictReader
print("csv.DictReader")
with open(FILE_NAME, encoding="utf-8", newline="") as file:
    dict_reader = csv.DictReader(file, delimiter=";")
    next(dict_reader)  # пропускаем 2-ю строку (русские названия), она не данные

    for i, row in enumerate(dict_reader):
        if ROWS_TO_SHOW is not None and i >= ROWS_TO_SHOW:
            break
        print(f"Запись {i + 1}: {row['Name']}")
        print(f"  Округ:        {row['Area']}")
        print(f"  Район:        {row['District']}")
        print(f"  Парк:         {row['Park name']}")
        print(f"  Сеть Wi-Fi:   {row['WiFi Name']}")
        print(f"  Зона покрытия: {row['Coverage area']} м")
        print(f"  Состояние:    {row['Function flag']}")
        print(f"  Доступ:       {row['Access flag']}")
        print(f"  Координаты:   {row['Longitude in WGS-84']}, {row['Latitude in WGS-84']}")
        print("-" * 50)
