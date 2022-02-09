a = list(map(int, input().split()))
index = 0
while index < len(a):
    if index + a[index] >= len(a)-1:
            print('1')
            break
    elif a[index] == 0 and index == 0:
        print('0')
        break
    else:
        if a[index] != 0 and a[index + a[index]] != 0:
            index = index + a[index]
        elif a[index] != 0:
            index = index + a[index] - 1
        else:
            index -= 1
else:
    print("0")
