import re
txt = input()
x = re.search('^a.*b$', txt)
if x:
    print("YES")
else:
    print("No")