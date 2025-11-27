import re

text = "Python is powerful Python"

pattern = r"Python"
match = re.match(pattern, text)

if match:
    print("Ditemukan di awal string", match.group())
else:
    print("Tidak ditemukan di awal string")