inp = open("input.txt", "r")
a = list(map(int, inp.read().split()))
ans = 1
for i in a:
    ans *= i
inp.close()
print(ans)
