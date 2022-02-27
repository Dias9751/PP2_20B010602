def my_gen():
    n = 1
    print('first time printing')
    yield n                   # здесь йелд это типа ретарн но действует только один раз 

    n += 1
    print('second time printing')
    yield n                   # когда вызываем второй раз действует это

    n += 1
    print('end')
    yield n                   #  третий раз это


# a = my_gen()
#
# next(a)
# next(a)
# next(a)
# next(a)

for item in my_gen():
    print(item)