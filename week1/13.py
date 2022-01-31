binary = str(input())[::-1]
length = len(binary)

cnt = 0
for i in range(length):
    cnt += int(binary[i])*2**i
print (cnt)