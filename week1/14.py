string = input()
bukva = input()
cnt = ans = -1

while len(string)>=len(bukva):
    if string.find(bukva)>=0  and cnt == -1:
        ans = string.find(bukva)
        cnt += 1 + ans
        string = string[cnt::1]
    elif string.find(bukva)>=0  and cnt != -1:
        cnt += 1 + string.find(bukva)
        string = string[string.find(bukva)+1::1]
    else:
        break

if ans == cnt and ans != -1:
    print(ans)
elif ans != cnt and ans != -1:
    print (ans, cnt)
