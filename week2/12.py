n, x = map(int, input().split()) 
a = [0]*n
for i in range(n):
    a[i] = x + 2*i
ans = i = 0
while i < n:
    ans = ans^a[i]
    i += 1
print(ans)