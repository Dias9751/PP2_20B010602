class MyClass:

    def getString(self, k):
        self.x = k

    def printString(self):
        print(self.x)


x = input()
a = MyClass()
a.getString(x)
a.printString()