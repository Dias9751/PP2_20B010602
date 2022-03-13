import re
inp = open("input.txt", "r")
out = open("output.txt", "w")
s =inp.read()
l = len(s)
for i in range(int(len(s)/2)):
    if s[l-1] == s[i]:
        l -=1
    else:
        l = -1
        break
if l== -1:
    out.write("It is not Palindrome")
else:
    out.write("It is Palindrome")
