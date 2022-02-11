a = list(map(int, input().split()))
index = max_n = max_i =0
while index < len(a):
    if index + a[index] >= len(a)-1:
            index += a[index] 
            break
    elif a[index] == 0:
        break
    else:
        for j in range(index+1, index + a[index]+1):
            if a[j]> max_n:
                max_n = a[j]
                max_i = j
        index += max_i
        max_n = max_i = 0

if index >= len(a)-1:
    print('1')
else:
    print('0')