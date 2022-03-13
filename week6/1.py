#regex
import re
txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)
print (x)

x1 = re.findall("ai", txt)
print(x1)

x3 = re.split("\s", txt)
print(x3)

x4 = re.sub("\s", "9", txt)
print(x4)

x5 = re.search(r"\bS\w+", txt)
print(x5.span())
print(x5.string)
print(x5.group())

#.........