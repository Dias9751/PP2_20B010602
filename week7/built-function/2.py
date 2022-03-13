import re
inp = open("input.txt", "r")
s =inp.read()
qst = re.findall("[A-Z]", s)
qs = re.findall("[a-z]", s)
print(len(qst))
print(len(qs))