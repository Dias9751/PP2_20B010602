# iterators итераторы
# __iter__() and __next__()
mytuple = ("apple", "banana", "cherry")
myit = iter(mytuple)
print(next(myit))
print(next(myit))
print(next(myit))

mystr = "nan"
myit = iter(mystr)
print(next(myit))
print(next(myit))
print(next(myit))
#*************************************************************************************#
class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self

  def __next__(self):
    x = self.a
    self.a += 1
    return x

    """def __next__(self):
    if self.a <= 20:
      x = self.a
      self.a += 1
      return x
    else:
      raise StopIteration"""          # StopIterator останавливает итерацию

myclass = MyNumbers()
myiter = iter(myclass)

print(next(myiter))
print(next(myiter))
print(next(myiter))
#************************************************************************************#

def myfunc():
  global x
  x = 300

myfunc()
print(x)