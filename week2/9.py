l = int(input())
a = list(map(int, input().split()))
max1 = 1
max2 = 1
for i in range(l):
    x = a[i]
    if x > max1:
        max2 = max1
        max1 = a[i]
    elif x > max2:
        max2 = x
print (max1*max2)
