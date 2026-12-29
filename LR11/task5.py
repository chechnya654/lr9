import re

def writters(match):
    name, father, surname, title = match.groups()
    return f"{surname}, {name[0]}. {father[0]}. {title}"

books = [
    "Лев Николаевич Толстой. Война и мир",
    "Фёдор Михайлович Достоевский. Преступление и наказание",
    "Александр Сергеевич Пушкин. Евгений Онегин",
    "Михаил Афанасьевич Булгаков. Мастер и Маргарита",
]

pattern = r"^(\w+)\s+(\w+)\s+(\w+)\.\s*(.+)$"

for book in books:
    print(re.sub(pattern, writters, book))