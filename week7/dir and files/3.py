import os 
path = 'C:/py_pp2/week7/built-function'
if os.path.exists(path):
    for target in os.listdir(path):
        target_path = os.path.join(path, target)
        if os.path.isfile(target_path):
            print(f'FILE: {target_path}')
        if os.path.isdir(target_path):
            print(f'DIR: {target_path}')
else:
    print("it isn't exists")