import math
n = int(input("Input number of sides: "))
l = int(input("Input the length of a side: "))
s = l*l*n/(4*math.tan(math.pi/n))
print("The area of the polygon is: {0:.2f}".format(s) )