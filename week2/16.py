c = int(input())
a = [0]*c
cnt = sum1 =0
for i in range(0, c):
    inp = input().split()
    operation = inp[0]
    if operation == '1':
        a[cnt] = inp[1]
        cnt +=1
    elif operation == '2':
        print (a[sum1], end= " ")
        sum1 += 1

        
        