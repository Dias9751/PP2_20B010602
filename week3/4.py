# datetimeдля работы с датами как объектами даты
import datetime
x = datetime.datetime.now()
print(x)
print(x.year)
print(x.strftime("%A"))
print(x.strftime("%B"))

x1 = datetime.datetime(2020, 5, 17) # создание своей даты
print(x1)

# math, который расширяет список математических функций
x2 = min(5, 10, 25)
y = max(5, 10, 25)
print(x2)
print(y)

x3 = abs(-7.25)
print(x3)

y2 = pow(4, 3)
print(y2)

import math
x4 = math.sqrt(64)
print(x4)

x5 = math.ceil(1.4)
y3 = math.floor(1.4)
print(x5) # returns 2
print(y3) # returns 1

y4 = math.pi
print(y4)


