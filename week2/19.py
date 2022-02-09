text = input()
length = len(text)
cnt = 0
while length != 0:
    if text[0] == '}' or text[0] == ']' or text[0] == ')':
        break
    else:
        if text[0] == '{':
            for j in range(1, length):
                if text[j] == '}':
                    cnt += 1
                    text = text[1:j] + text[j+1:]
                    length -= 2
                    break
            if cnt == 0:
                break
            else:
                cnt = 0
        elif text[0] == '[':
            for j in range(1, length):
                if text[j] == ']':
                    cnt += 1
                    text = text[1:j] + text[j+1:]
                    length -= 2
                    break
            if cnt == 0:
                break
            else:
                cnt = 0
        elif text[0] == '(':
            for j in range(1, length):
                if text[j] == ')':
                    cnt += 1
                    text = text[1:j] + text[j+1:]
                    length -= 2
                    break
            if cnt == 0:
                break
            else:
                cnt = 0
if length == 0:
    print ("Yes")
else:
    print("No")