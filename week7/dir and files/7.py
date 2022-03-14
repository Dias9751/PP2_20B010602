import os
path = 'C:/py_pp2/week7/built-function/input.txt'
f = open(path, "r")
t = open('C:/py_pp2/week7/built-function/output.txt', "w")
ans = f.read()
t.write(ans)