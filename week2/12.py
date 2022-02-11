inp = input().split()
if len(inp)>1:
    n = int(inp[0])
    x = int(inp[1])
else:
    n = int(inp[0])
    x = int(input())
a = [0]*n
for i in range(n):
    a[i] = x + 2*i
ans = i = 0
while i < n:
    ans = ans^a[i]
    i += 1
print(ans)