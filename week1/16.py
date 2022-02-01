letter = input() + "  "
cnt = 0
while len(letter)>1:
    enter = letter.find(" ")
    if enter >= 3 and cnt==0:
        new_str = letter[0: enter + 1]
        letter = letter[enter +1::]
        cnt += 1
    elif enter >= 3 and cnt!=0:
        new_str = new_str + letter[0: enter + 1]
        letter = letter[enter +1::]
    else:
        letter = letter[enter +1::]
print (new_str)