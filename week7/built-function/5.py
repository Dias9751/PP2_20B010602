import re
inp = open("input.txt", "r")
out = open("output.txt", "w")
s = inp.read()
if s[0] == '(' and s[len(s)-1] == ')' and len(s)>3:
    x = True
else: x = False
out.write(str(x))