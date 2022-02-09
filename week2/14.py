n1 = int(input())     # cnt of demons
a1 = [ [0]*2 for i in range(n1)]      # demons

for i in range(n1):
    text = input().split() 
    a1 [i][0] = text[0]
    a1 [i][1] = text[1]

n2 = int(input())        # cnt of hunters
a2 = [ [0]*3 for i in range(n2)]      # hunters
for i in range(n2): 
    text = input().split() 
    a2 [i][0] = text[0]
    a2 [i][1] = text[1]
    a2 [i][2] = int(text[2])

cnt = 0     # kill demons
i = j =0
while n1 > i:
    while n2 > j:
        if a1[i][1] == a2[j][1] and a2[j][2] != 0:
            cnt += 1
            a2[j][2] -= 1
            if i < n1-1 :
                i += 1
                j = 0
            else:
                break
        else:
            j += 1
    i += 1
    j =0

print("Demons left:", n1 - cnt)
