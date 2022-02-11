def get_key(d, value):
    for k, v in d.items():
        if v == value:
            return k

n = input().split('+')
a = {"ONE":"1", "TWO":"2", "THR":"3", "FOU":"4", "FIV":"5", "SIX":"6", "SEV":"7", "EIG":"8", "NIN":"9", "ZER":"0"}
cnt = 0
num1 = num2 =""
for i in range(0, len(n[0]), 3):
    first_num = n[0]
    num = a.get(first_num[i:i+3])
    num1 = num1 + num
for i in range(0, len(n[1]), 3):
    second_num = n[1]
    num = a.get(second_num[i:i+3])
    num2 = num2 + num
number1 = int(num1)
number2= int(num2)
ans = number1 + number2
ans2 = str(ans)
for i in ans2:
    print(get_key(a, i), end = "")

