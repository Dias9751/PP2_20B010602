#try except finally
"""
Блок tryпозволяет проверить блок кода на наличие ошибок.

Блок exceptпозволяет обработать ошибку.

Блок elseпозволяет выполнять код при отсутствии ошибок.

Блок finallyпозволяет выполнять код независимо от результата блоков try- и exclude.
"""
try:
  print(x)
except NameError:
  print("Variable x is not defined")
except:
  print("Something else went wrong")


try:
  print("Hello")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong")


try:
  print(x)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished")


# raise вызывает ошибку питона
x = -1
if x < 0:
  raise Exception("Sorry, no numbers below zero")


