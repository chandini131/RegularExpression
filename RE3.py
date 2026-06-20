
import re
p1=r"\d+"
s=input("Enter a text:")
ans=re.findall(p1,s)
if ans:
    print(*ans)
else:
    print("Match not found")



