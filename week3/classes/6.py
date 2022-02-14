"""def myfunc(n):
  return lambda a : a * n  #Используйте это определение функции, чтобы создать функцию, которая
mydoubler = myfunc(2)      #всегда удваивает число, которое вы отправляете
print(mydoubler(11))"""

class MyClass:
    def __init__(self, a):
        self.a = a
        self.cnt = 0
        self.b = []

    def filter(self):
        for i in range(len(self.a)):
            for j in range(2, self.a[i]): 
                if self.a[i]%j == 0: 
                    self.cnt += 1

            if self.cnt == 0:
                self.b.append(self.a[i])
            else:
                self.cnt = 0

        return self.b
            

x = list(map(int, input().split()))
c = MyClass(x)
print(c.filter())
