import random

x = 35e3        # е деген 10 нын дарежесы
y = 12E4
z = -87.7e100

print(type(x))
print(type(y))
print(type(z))

print(random.randrange(1, 10))

a = "   Hello, World!    "        # str
print(len(a))
print (a[5])
print("World" in a)        # boolean

if "free" not in a:
    print("No, 'free' is not present.")
else:
    print ("Yes")

print(a[2:5])
print(a[:5])
print(a[2:])
print(a.upper())      # барлыгын улкен арыпке айналдырады
print(a.lower())
print(a.strip())      # проста так турган пробелдарды ошыреды


quantity = 3
itemno = 567
price = 49.95
myorder = "I want {} pieces of item {} for {} dollars."       # орнына кою
print(myorder.format(quantity, itemno, price))


print('\n\n\n')
txt = "We are the so-called \"Vikings\" from the north."       # ортасына ковычка алу
print(txt) 


#\'	Single Quote	
#\\	Backslash	
#\n	New Line	
#\r	Carriage Return	
#\t	Tab	
#\b	Backspace	       Hello \bWorld! - HelloWorld!
#\f	Form Feed	       
#\ooo	Octal value	   \110\145\154\154\157 - Hello
#\xhh	Hex value      \x48\x65\x6c\x6c\x6f - Hello


