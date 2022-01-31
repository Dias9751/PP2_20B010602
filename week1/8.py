a=input()
cnt=0
b = len(a)
for i in range(b):
    cnt += ord(a[i])
if cnt >= 300:
    print("It is tasty!")
else:
    print("Oh, no!")
