import re

s = input("Enter text: ")
s1 = re.findall(r"\b[rR]\w+o\b", s)

print(s1)
