import re
txt = input()
x = re.findall('ab{2}$|ab{3}$', txt)
if x:
    print("YES")
else:
    print("No")