#List
thislist = ["apple", "banana", "cherry"]
print(len(thislist))
print(thislist[-1])
print(type(thislist))
print(thislist[2:3])
print(thislist[-2:-1])
print(thislist[:2])
thislist[1] = "blackcurrant"
print(thislist)

thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)

thislist[1:2] = ["blackcurrant", "watermelon"]
print(thislist)

thislist.insert(2, "watermelon")
print(thislist)

thislist.append("orange")
print(thislist)

thislist.sort()
print(thislist)

list2 = ["abc", 34, True, 40, "male"]

thislist1 = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist1)


thislist3 = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist3.extend(tropical)
print(thislist3)
thislist3.remove("banana")
print(thislist3)

thislist3.pop(1)
print(thislist3)

thislist3.pop()
print(thislist3)

del thislist3[0]
print(thislist3)

del thislist  # можно удалить весь массив лист
# если здесь написать принт() то выйдет ошибка

thislist3 = ["apple", "banana", "cherry"]
thislist3.clear()
print(thislist3)

thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist] # можно писать вот так кратко функцию фор цикл

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)

newlist1 = [x for x in range(10)]
print(newlist1)

newlist1 = [x.upper() for x in fruits]
print(newlist1)

newlist2 = ['hello' for x in fruits]
print(newlist2)

newlist3 = [x if x != "banana" else "orange" for x in fruits]
print(newlist3)

thislist4 = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist4.sort(reverse = True)
print(thislist4)

def myfunc(n):
  return abs(n - 50)  #modul
thislist5 = [100, 50, 65, 82, 23]
thislist5.sort(key = myfunc)
print(thislist5)

thislist6 = ["banana", "Orange", "Kiwi", "cherry"]
thislist6.sort(key = str.lower)
print(thislist6)

thislist6.reverse()
print(thislist6)