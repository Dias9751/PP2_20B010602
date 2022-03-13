import re
txt = input()
x = re.search('[A-Z]{1}[a-z]', txt)
if x:
    print("YES")
else:
    print("No")