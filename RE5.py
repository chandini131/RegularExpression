import re
s=input("Enter a text:")
s=re.sub(r"\d+","###",s)
print(s)