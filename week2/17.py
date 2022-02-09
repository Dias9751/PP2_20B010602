c = int(input())
sum1 = sum2 = sum3 = cnt = plagiat =0
b= [0]
while c > 0:
    password = input()
    for i in range(len(password)):
        if ord(password[i]) >= 65 and ord(password[i])<=90:
            sum1 += 1
        elif ord(password[i]) >= 97 and ord(password[i])<=122:
            sum2 += 1
        elif ord(password[i]) >= 48 and ord(password[i])<=57:
            sum3 += 1
    if sum1>0 and sum2>0 and sum3 > 0:
        if cnt == 0:
            b[cnt] = password
            cnt += 1
        else:
            for i in range(cnt):
                if b[i] == password:
                    plagiat += 1
            if plagiat>0:
                plagiat = 0
            else:
                b.append(password)
                cnt += 1
   
    sum1 = sum2 = sum3 = 0
    c -= 1
b.sort()
print (cnt)
for i in range(cnt):
    print(b[i])
    