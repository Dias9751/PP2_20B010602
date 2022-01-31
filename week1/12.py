cnt = int(input())
while cnt>0:
    x = int(input())
    if x<=10:
        print("Go to work!")
    elif x>10 and x<=25:
        print("You are weak")
    elif x>25 and x<=45:
        print("Okay, fine")
    else:
        print("Burn! Burn! Burn Young!")
    cnt -=1