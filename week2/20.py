import operator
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

a1 = sorted(a, key=operator.itemgetter(2, 1, 0))

for i in range(cnt):
    print('{:02}'.format(a1[i][0]), '{:02}'.format(a1[i][1]), '{:04}'.format(a1[i][2]))

"""
for i in range(cnt):
    if a1[i][0]<10:
        print ('0' + str(a1[i][0]), end = " ")
    else:
        print (a1[i][0], end = " ")

    if a1[i][1]<10:
        print ('0' + str(a1[i][1]), end = " ")
    else:
        print (a1[i][1], end = " ")
    if a1[i][2]<10:
        print ('000' +  str(a1[i][2]))
    elif a1[i][2]<100:
        print ('00' + str(a1[i][2]))
    elif a1[i][2]<1000:
        print ('0' + str(a1[i][2]))
    else:
        print (a1[i][2])"""