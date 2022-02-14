from task2 import Shape
class Rectangle(Shape):
    def __init__(self, length, heigh):
        super().__init__()
        self.length = length
        self.heigh = heigh
    
    def getArea2(self):
        s = self.length * self.heigh
        return s

l2 = int(input())
h = int(input())
rec = Rectangle(l2, h)
print(rec.getArea2())