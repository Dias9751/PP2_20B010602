n = int(input())
a = list(map(int, input().split()))
max1 = -1
min1 = a[0]
cnt  = 0
for i in range(n):
    if max1 < a[i]: max1 = a[i]
    if min1> a[i]: min1 = a[i]
    cnt += a[i]
print(max1) 
print(min1) 
print(cnt/n) 
    
  
