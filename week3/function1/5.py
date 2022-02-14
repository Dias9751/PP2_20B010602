def permutation(s):
    s = ''.join(sorted(s))
    s += " It is OK"
    print (s)

text = input()
permutation(text)