#List
thislist = ["apple", "banana", "cherry"]        #copy list
mylist = thislist.copy()
print(mylist)

mylist1 = list(thislist)    #copy list
print(mylist1)

fruits = ['apple', 'banana', 'cherry']
x = fruits.index("cherry")
print(x)

points = [1, 4, 2, 9, 7, 8, 9, 3, 1]
y = points.count(9)

#Tuple  тоже лист, массив бырак озгертуге болмайды жакша ышынде жазылады
thistuple = ("apple", "banana", "cherry")
print(thistuple)

x = ("apple", "banana", "cherry")    #изменение тупл
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x) 

thistuple = ("apple", "banana", "cherry")
y = ("orange",)   #бір зат добавлять ету ушын обязательно утыр кою керек
thistuple += y
print(thistuple)  

thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)

thistuple = ("apple", "banana", "cherry")
del thistuple
print(thistuple)

fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits
print(green)
print(yellow)
print(red)

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(green)
print(yellow)
print(red)

tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)

fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple)

