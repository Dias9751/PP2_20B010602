x = int(input())
cnt =0
while x != 0:
    if cnt == 0 :
        a = [x]
        cnt  += 1
    else:
        a.append(x)
        cnt += 1
    x = int(input())
sum1 = cnt
for i in range(int((cnt+1)/2)):
    if (i != sum1-1 or i+1 == sum1-1):
        print (a[i] + a[sum1-1], end = " ")
        sum1 -= 1
    else:
        print (a[i], end = " ")