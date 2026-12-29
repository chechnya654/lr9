import re

text = "Я иду в Африку. Он ест яблоки. Ёж и улитка"

pattern = r'\b[аеёиоуыэюя][а-яё]*\b'

words = re.findall(pattern, text, re.IGNORECASE)
print(text)
print(words)
