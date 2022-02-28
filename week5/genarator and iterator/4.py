class MyNumbers:
  def __init__(self, a):      
    self.a = a 

  def __iter__(self):
    return self

  def __next__(self):
    x = self.a
    self.a += 1
    return x**2


a = int(input())
b = int(input())
myclass = MyNumbers(a)
it = iter(myclass)

for i in range(b-a+1):
    j = i+a
    if i == b-a:
        print(next(it))
    else:
        print(next(it), end = ", ")