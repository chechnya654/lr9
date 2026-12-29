import re

text = "#FF5733 #abcdef #12345 #000000 #ABCDEF #GHIJKL a#112233b #1122334 #AaBbCc #1a2B3c #123456"

pattern = "#[\da-fA-F]{6}(?![\da-fA-F])"

colors = re.findall(pattern, text)
print(text)
print(colors)