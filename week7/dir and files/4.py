import os
import re
path = 'C:/py_pp2/week7/built-function/input.txt'
cnt = 0
if os.path.exists(path):
    f = open(path, "r")
    s = f.read()
    ans = re.findall("\n", s)
    print(len(ans)+1)

else:
    print("it isn't exists")

f.close()