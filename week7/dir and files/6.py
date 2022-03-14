import os
path = 'C:/py_pp2/week7/dir and files'
n = 65
while 91>n:
    f_n = chr(n)
    f =open(f'{f_n}.txt', "x")
    f.close()
    n += 1
    