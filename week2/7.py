# Class
class MyClass:
  x = 5
p1 = MyClass()
print(p1.x)

class Person:
  def __init__(self, name, age):      # __init__ это конструктор класса который принимает значение
    self.name = name                  # self это типа this
    self.age = age                    #  Функция __init__()вызывается автоматически каждый раз,
p1 = Person("John", 36)               #когда класс используется для создания нового объекта.
print(p1.name)
print(p1.age)

class Person1:
  def __init__(mysillyobject, name, age):
    mysillyobject.name = name
    mysillyobject.age = age

  def myfunc(abc):                     # здесь abc испоьзуем вместо self
    print("Hello my name is " + abc.name)
p1 = Person1("John", 36)
p1.age = 40                            # изменить
del p1.age                             # удалить
p1.myfunc()

