import os
# os.getcwd()                     возмет актуальный путь в терминале
# os.chdir(path)                  добавит папку если существует на актул путь

BASE_URL = os.getcwd()
# print(BASE_URL)
os.chdir('dir1')

with open('new_file.txt', 'w') as f:
    f.write('new file content')