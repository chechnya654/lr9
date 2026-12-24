import json
import urllib.request

URL = "https://jsonplaceholder.typicode.com/users"

with urllib.request.urlopen(URL) as response:
    users = json.loads(response.read().decode("utf-8"))

print(f"Получено пользователей: {len(users)}\n")

for user in users:
    print(f"Пользователь №{user['id']}")
    print(f"  Имя:     {user['name']}")
    print(f"  Город:   {user['address']['city']}")
    print(f"  Телефон: {user['phone']}")
    print("-" * 40)
