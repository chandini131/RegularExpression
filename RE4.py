import re
s=input("Enter a email:")
ans=re.findall(r"\b[a-zA-z0-9._%+-]+@[a-zA-z0-9.-]+\.[a-zA-z]{2,}\b",s)
if ans:
    print("valid email!")
else:
    print("invalid email?:")

