text = input()
length = len(text)
cnt = 0
while length != 0:
    if text[0] == '}' or text[0] == ']' or text[0] == ')':
        break
    else:
        if text[0] == '{' and text[length-1]== '}':
            text = text[1:length]
            length -= 2
        
        elif text[0] == '[' and text[length-1]== ']':
            text = text[1:length]
            length -= 2

        elif text[0] == '(' and text[length-1]== ')':
            text = text[1:length]
            length -= 2
        else:
            break
            
if length == 0:
    print ("Yes")
else:
    print("No")