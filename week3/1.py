# Python Inheritance Наследование Питона
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  pass

x = Student("Mike", "Olsen")
x.printname()
#********************************************************************************************************************#

class Student2(Person):
  def __init__(self, fname, lname):                # Когда вы добавите __init__()функцию, дочерний класс больше не будет наследовать родительскую __init__()функцию
      Person.__init__(self, fname, lname)          #Чтобы сохранить наследование родительской __init__() функции, добавьте вызов родительской __init__()функции
      #super().__init__(fname, lname)              # or super()функция, которая заставляет дочерний класс наследовать все методы и свойства своего родителя вместо этого верхнего случая
      self.graduationyear = 2019                   # новое свойства и функций 

      def welcome(self):
        print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)


x2 = Student2("Mike", "Olsen", 2019)
x2.welcome()