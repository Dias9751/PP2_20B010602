n = int(input())
a = [ [0]*2 for i in range(n)]
sum1 = max1 = 0
cnt =1
for i in range(n):
    text = input().split() 
    for j in range(cnt):
        if a[j][0] == text[0]:
            a[j][1] = a[j][1] + int(text[1])
            if a[j][1] > max1: max1 = a[j][1]
            sum1 = 1
    
    if sum1 == 1:
        sum1 = 0
    else:
        cnt+=1
        a[cnt-2][0] = text[0]
        a[cnt-2][1] = int(text[1])
        if a[cnt-2][1] > max1: max1 = a[cnt-2][1]
n= n -cnt +1

while n>0:
    a.pop()
    n -=1

a.sort(key = lambda x: x[0])

for i in range(0,cnt-1):
    if a[i][1] == max1:
        print (a[i][0], "is lucky!")
    else:
        print (a[i][0], "has to receive", max1 - a[i][1], "tenge")
    