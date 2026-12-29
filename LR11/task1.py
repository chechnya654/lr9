import re

text = "В 1 класс в 1 раз"

result = re.sub("1", "один", text)

print(text)
print(result)
