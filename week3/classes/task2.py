class Shape:
    def __init__(self):
        self.s = 0
    
    def area(self):
        return s

class Square(Shape):
    def __init__(self, length):
        super().__init__()
        self.length = length
    
    def getArea(self):
        s = self.length * self.length
        return s

l = int(input())
sq = Square(l)
print(sq.getArea())