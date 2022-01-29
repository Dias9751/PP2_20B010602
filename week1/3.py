x = "awesome"               # элементтерды кай жерде колдануга болады

def myfunc():
    x = "fantastic"
    print("Python is " + x)
            
myfunc()
         
print("Python is " + x)
        
def myf():
    global y        # егер функция ышынде гобал колдансак оны барлык жерде колдана аламыз
    y = 51
    print(y)

myf()

print (y)
print (type(y))             # нам показывает тип


a = "Hello World"                                 #	str	
b = 20                                            # int	
c = 20.5                                          # float	
d = 1j	                                          # complex	
e = ["apple", "banana", "cherry"]	              # list	
f = (5, 2.13, "banana", "cherry")	              # tuple	  тоже как массив 
g = range(6)	                                  # range	  генерирует числа до 6
h = {"name" : "John", "age" : 36}	              # dict	 типа мап 
i = {"apple", "banana", "cherry"}	              # set	
j= frozenset({"apple", "banana", "cherry"})	      # frozenset	
k = True	                                      # bool	
l = b"Hello"	                                  # bytes	
m = bytearray(5)	                              # bytearray	
n = memoryview(bytes(5))  	                      # memoryview

print (l)
print (n)