import os 
path = 'C:/py_pp2/week7/built-function/input.txt'
if os.path.exists("C:/py_pp2/week7/built-function/input.txt"):
    try:
        f = open(path, "r")
        t = open(path, "w")
        f.read()
        t.write("It is work")
        print("Work")
    except:
        print("Don't work")
else:
    print("it isn't exists")

t.close()
f.close()