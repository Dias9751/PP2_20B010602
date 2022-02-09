x = input()
cnt =0
while x != '0':
    if cnt == 0 :
        a = [list(map(int, x.split()))]
        cnt  += 1
    else:
        a.append(list(map(int, x.split())))
        cnt += 1
    x = input()