x, y = map(int, input().split())   # H
c = int(input())
a =  [ [0]*3 for i in range(c)]
for i in range(c):
    a[i][0], a[i][1] = map(int, input().split())
    i +=1

for i in range(c):
    a[i][2] = (x-a[i][0])**2 + (y-a[i][1])**2

a.sort(key = lambda x: x[2])

for i in range(c):
    print (a[i][0], a[i][1])