from datetime import datetime

d = datetime.fromisoformat(input())

print(d.strftime('%d.%m.%Y %H:%M'))