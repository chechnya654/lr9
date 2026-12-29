import re

text = "В 1 классе 11 детей, а в 21 комнате 1 стол"

result = re.sub(r"1", "один", text)

print(text)
print(result)
