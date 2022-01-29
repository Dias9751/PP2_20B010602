# String
xs = " Hello World "
print(len(xs))
print(xs[1])
xs1 = xs[2:5]
xs2 = xs.strip()
xs3 = xs.upper()
xs4 = xs.lower()
xs5 = xs.replace('H', 'J')

age = 36
txt1 = "My name is John, and I am {}"
print(txt1.format(age))


# Operators
print(10 * 5)
print(10 / 2)

fruits = ["apple", "banana"]
if "apple" in fruits:
  print("Yes, apple is a fruit!")

if 5 != 10:
  print("5 and 10 is not equal")

if 5 == 10 or 4 == 4:
  print("At least one of the statements is true")


