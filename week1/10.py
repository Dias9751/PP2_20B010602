z = int(input())
x = input()
if x == 'k':
    a = int(input())
    ans=0
    answer = "{:." + str(a) + "f}"
    ans = z/1024
#    print("%6.f" % ans)
    print(answer.format(ans))
#    print(f'{ans:.2f}')
else:
    print(z*1024)