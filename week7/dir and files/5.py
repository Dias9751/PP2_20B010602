import os
path = 'C:/py_pp2/week7/built-function'
cnt = 0
if os.path.exists(path):
    f = open('C:/py_pp2/week7/built-function/output.txt', "a")
    for target in os.listdir(path):
        target_path = os.path.join(path, target)
        if os.path.isfile(target_path):
            f.write(f"\nFILE: {target_path}")
        if os.path.isdir(target_path):
            f.write(f" \nDIR: {target_path}")
else:
    print("it isn't exists")