string = input()
bukva = input()
cnt = ans = ans2 = 0
while len(string)>=len(bukva):
    if string.find(bukva)>=0  and cnt == 0:
        ans = string.find(bukva)
        cnt += 1
        string = string[string.find(bukva)+1::1]
    elif string.find(bukva)>=0  and cnt != 0:
        ans2 = string.find(bukva)
        string = string[string.find(bukva)+1::1]
    else:
        break
    

if ans == ans2 and ans != 0:
    print(ans)
elif ans != ans2 and ans != 0:
    print (ans, " ", ans2)
