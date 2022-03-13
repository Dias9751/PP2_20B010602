f = open('input.txt', 'r')  # open(path, mode) - mode = 'r', 'w', 'a', 'x'
# print(f)
# print(f.read())
# line1 = f.readline()
# line2 = f.readline()
# line3 = f.readline()
# line4 = f.readline()
# line5 = f.readline()
#
# print(line1, line2, line3, line4, line5)

# lines = f.readlines()
# print(lines)

for line in f:
    print(line)

f.close()

# with open('input.txt', 'w') as f:
#     f.write('hello world')
#     f.write('test line')
#     f.close()

# with open('input.txt', 'a') as f:
#     f.write('\n new appended line 1')
#     f.write('\n new appended line 2')

# with open('input1.txt', 'x') as f:
#     f.write('create mode')