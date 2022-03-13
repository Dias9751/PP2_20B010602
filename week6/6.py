import re
txt = input()
x = re.sub("\W", ":", txt)
print(x)
