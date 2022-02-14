def palindrom(t):
    length = len(t)-1
    cnt = 0
    for i in range(int(len(t)/2)):
        if t[i] == t[length]:
            cnt += 1
        length -= 1
    
    if cnt == int(len(t)/2):
        print("True")
    else: print("False")

text = input()
palindrom(text)