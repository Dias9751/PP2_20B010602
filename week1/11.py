s, cnt = map(int, input().split()) 
sum = 0
if s<=500 and cnt%2==0:
    for i in range(2, int(s/2)+1):
        if s%i==0:
            print("Try next time!")
            break
    else:
        print("Good job!")
else:
    print("Try next time!")

