#Lambda        lambda arguments : expression
#Лямбда-функция — это небольшая анонимная функция.
#Лямбда-функция может принимать любое количество аргументов, но может иметь только одно выражение.
x = lambda a: a + 10
print(x(5))       # 15

x = lambda a, b : a * b  # 30
print(x(5, 6))

x = lambda a, b, c : a + b + c
print(x(5, 6, 2))           #13

def myfunc(n):
  return lambda a : a * n  #Используйте это определение функции, чтобы создать функцию, которая
mydoubler = myfunc(2)      #всегда удваивает число, которое вы отправляете
print(mydoubler(11))