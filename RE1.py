import re
s=input("Enter A text:")
s1=re.findall(r"\b[aA]\w*", s)
print(s1)

