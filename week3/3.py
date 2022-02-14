# Module
# Чтобы создать модуль, просто сохраните нужный код в файле с расширением .py
import mymodule as mx # mymodule.py
# from mymodule import greeting   можно вот так импортировать только одну функцую
mx.greeting("Jonathan")

# В Python есть несколько встроенных модулей, которые вы можете импортировать в любое время.
import platform
x = platform.system()
print(x)

#Существует встроенная функция для вывода списка всех имен функций (или имен переменных) в модуле. Функция dir():
x = dir(platform)
print(x)
