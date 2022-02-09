essey = input().split()
cnt = plagiat = 0
for i in range(len(essey)):
    length_of_word = len(essey[i])
    word = essey[i]
    if ord(word[length_of_word-1]) >=33 and ord(word[length_of_word-1])<=47:
        essey[i] = word[:length_of_word -1]
    elif ord(word[length_of_word-1]) >=58 and ord(word[length_of_word-1])<=64:
        essey[i] = word[:length_of_word -1]
    if cnt == 0:
        a = [essey[i]]
        cnt  += 1
    else:
        for j in range(cnt):
            if a[j] == essey[i]:
                plagiat += 1
        if plagiat > 0:
            plagiat = 0
        else:
            a.append(essey[i])
            cnt += 1
a.sort()
print(cnt)
for i in range(cnt):
    print(a[i])


